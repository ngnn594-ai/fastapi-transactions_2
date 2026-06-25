from pydantic import BaseModel , Field
from datetime import date , datetime
from typing import Optional
from enum import Enum


class TransactionType(str, Enum):
    income = "income"
    expense = "expense"


class TransactionBase(BaseModel):
    id: int
    type: TransactionType
    amount: float = Field(gt=0)
    category: str = Field(min_length=3, max_length=20)
    date: date
    comment: str = Field(min_length=3, max_length=20)

class TransactionCrete(BaseModel):
    type: TransactionType
    amount: float = Field(gt=0)
    category: str = Field(min_length=3, max_length=20)
    date: date
    comment: str = Field(min_length=3, max_length=20)

class TransactionUpdate(BaseModel):
    type: TransactionType | None = None
    amount: float | None = Field(default=None, gt=0)
    category: str | None = Field(default=None, min_length=3, max_length=20)
    date: str | None = None
    comment: str | None = Field(default=None, min_length=3, max_length=20)

class TransactionFilter(BaseModel):
    category: Optional[str] = None
    date_from: Optional[date] = None
    date_to: Optional[date] = None