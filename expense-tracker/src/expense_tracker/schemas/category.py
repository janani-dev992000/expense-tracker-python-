from pydantic import BaseModel,Field,ConfigDict
from datetime import datetime,timedelta,timezone

class CategoryCreate(BaseModel):
    name:str=Field(min_length=2,max_length=100)
    description:str |None = None

class CategoryUpdate(BaseModel):
    name :str |None = Field(
        default=None,
        min_length=2,
        max_length=100
    )
    description:str |None =None

class CategoryResponse(BaseModel):
    id:int
    name:str
    description:str|None
    user_id:int
    created_at:datetime
    updated_at:datetime

    model_config = ConfigDict(from_attributes=True) 



class CategoryUpdate(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=100
    )

    description: str | None = None