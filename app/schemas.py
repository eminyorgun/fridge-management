from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional
from app.models import FoodCategory


class FridgeBase(BaseModel):
    name: str
    location: Optional[str] = None


class FridgeCreate(FridgeBase):
    pass


class FridgeUpdate(BaseModel):
    name: Optional[str] = None
    location: Optional[str] = None


class FridgeResponse(FridgeBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class FreezerBase(BaseModel):
    name: str
    fridge_id: int


class FreezerCreate(FreezerBase):
    pass


class FreezerUpdate(BaseModel):
    name: Optional[str] = None
    fridge_id: Optional[int] = None


class FreezerResponse(FreezerBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True


class FoodBase(BaseModel):
    name: str
    category: FoodCategory
    quantity: int = Field(default=1, ge=1)
    expiry_date: Optional[datetime] = None
    fridge_id: Optional[int] = None
    freezer_id: Optional[int] = None


class FoodCreate(FoodBase):
    pass


class FoodUpdate(BaseModel):
    name: Optional[str] = None
    category: Optional[FoodCategory] = None
    quantity: Optional[int] = Field(default=None, ge=1)
    expiry_date: Optional[datetime] = None
    fridge_id: Optional[int] = None
    freezer_id: Optional[int] = None


class FoodResponse(FoodBase):
    id: int
    created_at: datetime
    updated_at: datetime

    class Config:
        from_attributes = True

