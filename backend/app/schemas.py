from __future__ import annotations

from pydantic import AliasChoices, BaseModel, Field, field_validator


class LoginRequest(BaseModel):
    email: str
    password: str


class CreateOrderRequest(BaseModel):
    latitude: float = Field(validation_alias=AliasChoices("latitude", "lat"))
    longitude: float = Field(validation_alias=AliasChoices("longitude", "lon"))
    subtotal: float
    timestamp: str | None = None

    @field_validator("subtotal")
    @classmethod
    def subtotal_must_be_positive(cls, value: float) -> float:
        if value <= 0:
            raise ValueError("subtotal must be positive")
        return value

    @field_validator("latitude")
    @classmethod
    def latitude_range(cls, value: float) -> float:
        if value < -90 or value > 90:
            raise ValueError("latitude must be between -90 and 90")
        return value

    @field_validator("longitude")
    @classmethod
    def longitude_range(cls, value: float) -> float:
        if value < -180 or value > 180:
            raise ValueError("longitude must be between -180 and 180")
        return value


class OrdersQueryParams(BaseModel):
    page: int = 1
    limit: int = 10
    county: str | None = None
    city: str | None = None
    from_: str | None = Field(default=None, alias="from")
    to: str | None = None
    min_tax_rate: float | None = Field(default=None, alias="minTaxRate")
    max_tax_rate: float | None = Field(default=None, alias="maxTaxRate")

    @field_validator("page")
    @classmethod
    def page_positive(cls, value: int) -> int:
        if value < 1:
            raise ValueError("page must be >= 1")
        return value

    @field_validator("limit")
    @classmethod
    def limit_range(cls, value: int) -> int:
        if value < 1 or value > 100:
            raise ValueError("limit must be between 1 and 100")
        return value


class LoginResponse(BaseModel):
    accessToken: str
