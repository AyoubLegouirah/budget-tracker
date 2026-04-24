from datetime import date as date_type
from typing import Optional

from pydantic import BaseModel, Field

from backend.models.transaction import TransactionType, Category


class TransactionCreate(BaseModel):
    amount: float = Field(..., gt=0)
    type: TransactionType
    category: Category
    description: Optional[str] = None
    date: Optional[date_type] = None


class TransactionResponse(BaseModel):
    id: int
    amount: float
    type: TransactionType
    category: Category
    description: Optional[str]
    date: date_type

    class Config:
        from_attributes = True