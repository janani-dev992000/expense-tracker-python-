from fastapi import APIRouter ,Depends ,status

from expense_tracker.models.user import User
from expense_tracker.schemas.category import( CategoryCreate,CategoryResponse)
from expense_tracker.schemas.category import (CategoryCreate,CategoryResponse)
from expense_tracker.dependencies.category import get_category_controller
from expense_tracker.controllers.category_controller import CategoryController
from expense_tracker.dependencies.auth import get_current_user
router = APIRouter(
    prefix="/categories",
    tags=["Categories"]
)

@router.post(
    "/",
    response_model=CategoryResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_category(
    category_data: CategoryCreate,
    current_user:User =Depends(get_current_user),
    controller:CategoryController=Depends(get_category_controller)
):
    return await controller.create_category(
        category_data=category_data,
        current_user=current_user
    )