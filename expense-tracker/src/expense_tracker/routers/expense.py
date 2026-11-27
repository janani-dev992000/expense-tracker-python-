
from fastapi import (
    APIRouter,
    Depends,
    status,
    Query
)

from expense_tracker.schemas.expense import (
    ExpenseCreate,
    ExpenseUpdate,
    ExpenseResponse,ExpenseWithTagsResponse
)

from expense_tracker.models.user import User

from expense_tracker.dependencies.auth import get_current_user
from expense_tracker.dependencies.expense import get_expense_controller

from expense_tracker.controllers.expense import ExpenseController
from expense_tracker.schemas.tag import AssignTagsRequest

router = APIRouter(
    prefix="/expenses",
    tags=["Expenses"]
)


# CREATE EXPENSE
@router.post(
    "/",
    response_model=ExpenseResponse,
    status_code=status.HTTP_201_CREATED
)
async def create_expense(
    expense_data: ExpenseCreate,
    current_user: User = Depends(get_current_user),
    controller: ExpenseController = Depends(get_expense_controller)
):
    return await controller.create_expense(
        expense_data=expense_data,
        current_user=current_user
    )


# GET ALL EXPENSES
@router.get(
    "/",
    response_model=list[ExpenseResponse]
)
async def get_all_expenses(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    current_user: User = Depends(get_current_user),
    controller: ExpenseController = Depends(get_expense_controller)
):
    return await controller.get_all_expenses(
        current_user=current_user,
        skip=skip,
        limit=limit
    )

@router.get(
    "/with-tags",
    response_model=list[ExpenseWithTagsResponse]
)
async def get_all_expenses_with_tags(
    skip: int = 0,
    limit: int = 10,
    controller: ExpenseController = Depends(get_expense_controller),
    current_user=Depends(get_current_user)
):
    return await controller.get_all_expenses_with_tags(
        current_user,
        skip,
        limit
    )
# GET EXPENSE BY ID
@router.get(
    "/{expense_id}",
    response_model=ExpenseResponse
)
async def get_expense_by_id(
    expense_id: int,
    current_user: User = Depends(get_current_user),
    controller: ExpenseController = Depends(get_expense_controller)
):
    return await controller.get_expense_by_id(
        expense_id=expense_id
    )


# UPDATE EXPENSE
@router.put(
    "/{expense_id}",
    response_model=ExpenseResponse
)
async def update_expense(
    expense_id: int,
    expense_data: ExpenseUpdate,
    current_user: User = Depends(get_current_user),
    controller: ExpenseController = Depends(get_expense_controller)
):
    return await controller.update_expense(
        expense_id=expense_id,
        expense_data=expense_data
    )


# DELETE EXPENSE
@router.delete(
    "/{expense_id}"
)
async def delete_expense(
    expense_id: int,
    current_user: User = Depends(get_current_user),
    controller: ExpenseController = Depends(get_expense_controller)
):
    return await controller.delete_expense(
        expense_id=expense_id
    )

@router.post("/{expense_id}/tags")
async def assign_tags(
    expense_id:int,
    tag_data:AssignTagsRequest,
    controller:ExpenseController = Depends(get_expense_controller),
    current_user = Depends(get_current_user)
):
    return await controller.assign_tags(expense_id,tag_data,current_user
    )

@router.delete("/{expense_id}/tags")
async def remove_tags(
    expense_id: int,
    tag_data: AssignTagsRequest,
    controller: ExpenseController = Depends(get_expense_controller),
    current_user = Depends(get_current_user)
):
    return await controller.remove_tags(
        expense_id,
        tag_data,
        current_user
    )
@router.delete("/{expense_id}/tags")
async def remove_tags(
    expense_id: int,
    tag_data: AssignTagsRequest,
    controller: ExpenseController = Depends(get_expense_controller),
    current_user=Depends(get_current_user)
):
    return await controller.remove_tags(
        expense_id,
        tag_data,
        current_user
    )
