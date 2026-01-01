from pydantic import BaseModel, Field, validator
from datetime import datetime

class UserCreate(BaseModel):
    username: str
    password: str


class Token(BaseModel):
    access_token: str
    token_type: str

class TransactionCreate(BaseModel):
    amount: float = Field(gt=0, description="Amount must be greater than 0")
    category_id: int
    type: str

    @validator("type")
    def validate_type(cls, v):
        if v not in ["income", "expense"]:
            raise ValueError("type must be 'income' or 'expense'")
        return v


class TransactionOut(TransactionCreate):
    id: int
    created_at: datetime

    class Config:
        orm_mode = True

class CategoryCreate(BaseModel):
    name: str

class CategoryOut(CategoryCreate):
    id: int

    class Config:
        orm_mode = True

