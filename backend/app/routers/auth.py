from __future__ import annotations

from fastapi import APIRouter

from ..schemas import LoginRequest
from ..services.auth_service import login_admin

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login")
async def login(payload: LoginRequest):
    return login_admin(payload.email, payload.password)
