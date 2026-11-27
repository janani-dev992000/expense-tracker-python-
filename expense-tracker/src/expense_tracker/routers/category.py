from fastapi import APIRouter ,Depends ,status

from expense_tracker.models.user import User
from expense_tracker.schemas.category import( CategoryCreate,CategoryResponse,CategoryUpdate)
from expense_tracker.schemas.category import (CategoryCreate,CategoryResponse)
from expense_tracker.dependencies.category import get_category_controller
from expense_tracker.controllers.category_controller import CategoryController
from expense_tracker.dependencies.auth import get_current_user
from fastapi import Query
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


@router.get("/", response_model=list[CategoryResponse])
async def get_all_categories(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    controller: CategoryController = Depends(get_category_controller)
):
    return await controller.get_all_categories(
        current_user=current_user,
        skip=skip,
        limit=limit
    )

@router.get("/{category_id}",response_model=CategoryResponse )
async def get_category_by_id(category_id :int ,    current_user: User = Depends(get_current_user),
    controller: CategoryController = Depends(get_category_controller)):
        return await controller.get_category_by_id(category_id=category_id)

@router.put("/{category_id}",response_model=CategoryResponse)

async def update_category(
     category_id :int,
     category_data:CategoryUpdate,
     current_user:User = Depends(get_current_user),
     controller:CategoryController = Depends(get_category_controller)
):
     return await controller.update_category(
          catergory_id=category_id,
          category_data=category_data
     )

@router.delete("/{category_id}")
async def delete_category(
    category_id: int,
    current_user: User = Depends(get_current_user),
    controller: CategoryController = Depends(get_category_controller)
):
    return await controller.delete_category(
        category_id=category_id
    )