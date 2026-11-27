from pydantic import BaseModel ,Field,ConfigDict
from decimal import Decimal
from datetime import datetime

class ExpenseCreate(BaseModel):
    title:str =Field(min_length=2,max_length=100)
    description :str| None = Field(default= None,max_length=500)
    amount :Decimal =   Field(gt=0,max_digits=12,decimal_places=2)
    category_id:int

class ExpenseUpdate(BaseModel):
    title: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    description: str | None = Field(
        default=None,
        max_length=500
    )
    

    amount: Decimal | None = Field(
        default=None,
        gt=0,
        max_digits=12,
        decimal_places=2
    )

    category_id: int | None = None

class ExpenseResponse(BaseModel):
    id: int
    title: str
    description: str | None
    amount: Decimal
    category_id: int
    user_id: int
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)

from expense_tracker.schemas.tag import TagResponse


class ExpenseWithTagsResponse(ExpenseResponse):
    tags: list[TagResponse] = []