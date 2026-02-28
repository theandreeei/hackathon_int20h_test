from __future__ import annotations

import json
from typing import Annotated

from fastapi import APIRouter, Depends, File, Query, UploadFile
from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from ..auth import require_auth
from ..database import get_db
from ..exceptions import AppError
from ..models import Order
from ..schemas import CreateOrderRequest, OrdersQueryParams
from ..services.tax_service import calculate_taxes
from ..utils.csv_parser import parse_orders_csv
from ..utils.datetime_utils import parse_datetime_input

router = APIRouter(prefix="/orders", tags=["orders"], dependencies=[Depends(require_auth)])


def _serialize_order(order: Order) -> dict:
    jurisdictions = None
    if order.jurisdictions:
        try:
            jurisdictions = json.loads(order.jurisdictions)
        except json.JSONDecodeError:
            jurisdictions = None

    return {
        "id": order.id,
        "lat": order.latitude,
        "lon": order.longitude,
        "latitude": order.latitude,
        "longitude": order.longitude,
        "subtotal": order.subtotal,
        "composite_tax_rate": order.composite_tax_rate,
        "tax_amount": order.tax_amount,
        "total_amount": order.total_amount,
        "compositeTaxRate": order.composite_tax_rate,
        "taxAmount": order.tax_amount,
        "totalAmount": order.total_amount,
        "stateRate": order.state_rate,
        "countyRate": order.county_rate,
        "cityRate": order.city_rate,
        "specialRates": order.special_rates,
        "breakdown": {
            "state_rate": order.state_rate,
            "county_rate": order.county_rate,
            "city_rate": order.city_rate,
            "special_rates": [order.special_rates] if order.special_rates else [],
            "special_rates_total": order.special_rates,
        },
        "state": order.state,
        "county": order.county,
        "city": order.city,
        "jurisdictions": jurisdictions,
        "timestamp": order.timestamp.isoformat(),
        "createdAt": order.created_at.isoformat(),
    }


def _build_order_record(latitude: float, longitude: float, subtotal: float, timestamp: str | None) -> Order:
    if subtotal <= 0:
        raise AppError("subtotal must be positive", 400)

    parsed_timestamp = parse_datetime_input(timestamp, field_name="timestamp")
    taxes = calculate_taxes(latitude=latitude, longitude=longitude, subtotal=subtotal)
    return Order(
        latitude=latitude,
        longitude=longitude,
        subtotal=subtotal,
        composite_tax_rate=taxes["compositeTaxRate"],
        tax_amount=taxes["taxAmount"],
        total_amount=taxes["totalAmount"],
        state_rate=taxes["stateRate"],
        county_rate=taxes["countyRate"],
        city_rate=taxes["cityRate"],
        special_rates=taxes["specialRates"],
        state=taxes["jurisdictions"]["state"],
        county=taxes["jurisdictions"]["county"],
        city=taxes["jurisdictions"]["city"],
        jurisdictions=json.dumps(taxes["jurisdictions"]),
        timestamp=parsed_timestamp,
    )


@router.post("")
async def create_order(
    payload: CreateOrderRequest,
    db: Annotated[AsyncSession, Depends(get_db)],
):
    order = _build_order_record(
        latitude=payload.latitude,
        longitude=payload.longitude,
        subtotal=payload.subtotal,
        timestamp=payload.timestamp,
    )
    db.add(order)
    await db.commit()
    await db.refresh(order)
    return _serialize_order(order)


@router.post("/import")
async def import_orders(
    db: Annotated[AsyncSession, Depends(get_db)],
    file: UploadFile = File(...),
):
    if file is None:
        raise AppError("CSV file is required (multipart/form-data, field name: file).", 400)
    contents = await file.read()
    rows = parse_orders_csv(contents)

    if not rows:
        return {"processed": 0}

    orders = [
        _build_order_record(
            latitude=float(row["latitude"]),
            longitude=float(row["longitude"]),
            subtotal=float(row["subtotal"]),
            timestamp=str(row.get("timestamp") or ""),
        )
        for row in rows
    ]

    db.add_all(orders)
    await db.commit()
    return {"processed": len(orders)}


@router.get("")
async def list_orders(
    db: Annotated[AsyncSession, Depends(get_db)],
    page: int = Query(1),
    limit: int = Query(10),
    county: str | None = Query(default=None),
    city: str | None = Query(default=None),
    from_: str | None = Query(default=None, alias="from"),
    to: str | None = Query(default=None),
    min_tax_rate: float | None = Query(default=None, alias="minTaxRate"),
    max_tax_rate: float | None = Query(default=None, alias="maxTaxRate"),
):
    query_params = OrdersQueryParams(
        page=page,
        limit=limit,
        county=county,
        city=city,
        **{"from": from_, "to": to, "minTaxRate": min_tax_rate, "maxTaxRate": max_tax_rate},
    )

    stmt = select(Order)
    count_stmt = select(func.count(Order.id))

    if query_params.county:
        pattern = f"%{query_params.county.lower()}%"
        stmt = stmt.where(func.lower(Order.county).like(pattern))
        count_stmt = count_stmt.where(func.lower(Order.county).like(pattern))

    if query_params.city:
        pattern = f"%{query_params.city.lower()}%"
        stmt = stmt.where(func.lower(Order.city).like(pattern))
        count_stmt = count_stmt.where(func.lower(Order.city).like(pattern))

    if query_params.from_:
        from_dt = parse_datetime_input(query_params.from_, field_name="from")
        stmt = stmt.where(Order.timestamp >= from_dt)
        count_stmt = count_stmt.where(Order.timestamp >= from_dt)
    if query_params.to:
        to_dt = parse_datetime_input(query_params.to, field_name="to")
        stmt = stmt.where(Order.timestamp <= to_dt)
        count_stmt = count_stmt.where(Order.timestamp <= to_dt)

    if query_params.min_tax_rate is not None:
        stmt = stmt.where(Order.composite_tax_rate >= query_params.min_tax_rate)
        count_stmt = count_stmt.where(Order.composite_tax_rate >= query_params.min_tax_rate)
    if query_params.max_tax_rate is not None:
        stmt = stmt.where(Order.composite_tax_rate <= query_params.max_tax_rate)
        count_stmt = count_stmt.where(Order.composite_tax_rate <= query_params.max_tax_rate)

    offset = (query_params.page - 1) * query_params.limit
    stmt = stmt.order_by(Order.timestamp.desc()).offset(offset).limit(query_params.limit)

    items = (await db.execute(stmt)).scalars().all()
    total = int((await db.execute(count_stmt)).scalar() or 0)
    total_pages = max(1, (total + query_params.limit - 1) // query_params.limit)

    return {
        "data": [_serialize_order(item) for item in items],
        "meta": {
            "page": query_params.page,
            "limit": query_params.limit,
            "total": total,
            "totalPages": total_pages,
        },
    }
