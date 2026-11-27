
from sqlalchemy.ext.asyncio import AsyncSession

from expense_tracker.services.expense import ExpenseService
from expense_tracker.schemas.expense import (
    ExpenseCreate,
    ExpenseUpdate
)
from expense_tracker.models.user import User
from expense_tracker.schemas.tag import AssignTagsRequest
from expense_tracker.schemas.tag import AssignTagsRequest
class ExpenseController:

    def __init__(self, db: AsyncSession):
        self.expense_service = ExpenseService(db)

    # CREATE
    async def create_expense(
        self,
        expense_data: ExpenseCreate,
        current_user: User
    ):
        return await self.expense_service.create_expense(
            expense_data=expense_data,
            current_user=current_user
        )

    # GET ALL
    async def get_all_expenses(
        self,
        current_user: User,
        skip: int = 0,
        limit: int = 10
    ):
        return await self.expense_service.get_all_expenses(
            current_user=current_user,
            skip=skip,
            limit=limit
        )

    # GET BY ID
    async def get_expense_by_id(
        self,
        expense_id: int
    ):
        return await self.expense_service.get_expense_by_id(
            expense_id=expense_id
        )

    # UPDATE
    async def update_expense(
        self,
        expense_id: int,
        expense_data: ExpenseUpdate
    ):
        return await self.expense_service.update_expense(
            expense_id=expense_id,
            expense_data=expense_data
        )

    # DELETE
    async def delete_expense(
        self,
        expense_id: int
    ):
        return await self.expense_service.delete_expense(
            expense_id=expense_id
        )

    async def assign_tags(self,expense_id:int,tag_data:AssignTagsRequest,current_user):
        return await self.expense_service.assign_tags(
            expense_id,
            tag_data,
            current_user
        )
    async def remove_tags(
        self,
        expense_id: int,
        tag_data: AssignTagsRequest,
        current_user
    ):
        return await self.expense_service.remove_tags(
        expense_id,
        tag_data,
        current_user
    )

    async def remove_tags(
        self,
        expense_id: int,
        tag_data: AssignTagsRequest,
        current_user
    ):
        return await self.expense_service.remove_tags(
        expense_id,
        tag_data,
        current_user
    )


    async def get_all_expenses_with_tags(
        self,
        current_user,
        skip: int = 0,
        limit: int = 10
    ):
        return await self.expense_service.get_all_expenses_with_tags(
            current_user,
            skip,
            limit
        )