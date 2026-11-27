
from pydantic import BaseModel, Field, ConfigDict


# CREATE TAG
class TagCreate(BaseModel):
    name: str = Field(
        min_length=2,
        max_length=50
    )


# UPDATE TAG
class TagUpdate(BaseModel):
    name: str | None = Field(
        default=None,
        min_length=2,
        max_length=50
    )


# TAG RESPONSE
class TagResponse(BaseModel):
    id: int
    name: str
    user_id: int

    model_config = ConfigDict(from_attributes=True)
    
class AssignTagsRequest(BaseModel):
    tag_ids: list[int] = Field(min_length=1)