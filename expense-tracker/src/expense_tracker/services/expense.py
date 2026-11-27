
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select

from fastapi import HTTPException, status

from expense_tracker.models.expense import Expense
from expense_tracker.models.user import User
from expense_tracker.schemas.expense import (
    ExpenseCreate,
    ExpenseUpdate
)
from expense_tracker.models.tags import Tag
from expense_tracker.schemas.tag import AssignTagsRequest
from sqlalchemy.orm import selectinload
class ExpenseService:

    def __init__(self, db: AsyncSession):
        self.db = db

    # CREATE EXPENSE
    async def create_expense(
        self,
        expense_data: ExpenseCreate,
        current_user: User
    ) -> Expense:

        expense = Expense(
            title=expense_data.title,
            description=expense_data.description,
            amount=expense_data.amount,
            category_id=expense_data.category_id,
            user_id=current_user.id
        )

        try:
            self.db.add(expense)
            await self.db.commit()
            await self.db.refresh(expense)

            return expense

        except Exception:
            await self.db.rollback()
            raise

    # GET ALL EXPENSES
    async def get_all_expenses(
        self,
        current_user: User,
        skip: int = 0,
        limit: int = 10
    ):

        result = await self.db.execute(
            select(Expense)
            .where(Expense.user_id == current_user.id)
            .order_by(Expense.id.desc())
            .offset(skip)
            .limit(limit)
        )

        return result.scalars().all()

    # GET EXPENSE BY ID
    async def get_expense_by_id(
        self,
        expense_id: int
    ) -> Expense:

        result = await self.db.execute(
            select(Expense).where(
                Expense.id == expense_id
            )
        )

        expense = result.scalar_one_or_none()

        if not expense:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Expense not found"
            )

        return expense

    # UPDATE EXPENSE
    async def update_expense(
        self,
        expense_id: int,
        expense_data: ExpenseUpdate
    ) -> Expense:

        expense = await self.get_expense_by_id(
            expense_id=expense_id
        )

        update_data = expense_data.model_dump(
            exclude_unset=True
        )

        for field, value in update_data.items():
            setattr(expense, field, value)

        try:
            await self.db.commit()
            await self.db.refresh(expense)

            return expense

        except Exception:
            await self.db.rollback()
            raise

    # DELETE EXPENSE
    async def delete_expense(
        self,
        expense_id: int
    ):

        expense = await self.get_expense_by_id(
            expense_id=expense_id
        )

        try:
            await self.db.delete(expense)
            await self.db.commit()

            return {
                "message": "Expense deleted successfully"
            }

        except Exception:
            await self.db.rollback()
            raise

    async def assign_tags(
    self,
    expense_id: int,
    tag_data: AssignTagsRequest,
    current_user
):
    # Find expense belonging to current user
     result = await self.db.execute(
            select(Expense)
            .options(selectinload(Expense.tags))
            .where(
                Expense.id == expense_id,
                Expense.user_id == current_user.id
            )
        )

     expense = result.scalar_one_or_none()

     if not expense:
        raise HTTPException(
            status_code=404,
            detail="Expense not found"
        )

    # Fetch requested tags belonging to current user
     result = await self.db.execute(
        select(Tag).where(
            Tag.id.in_(tag_data.tag_ids),
            Tag.user_id == current_user.id
        )
    )

     tags = result.scalars().all()

    # Validate all requested tag IDs
     if len(tags) != len(set(tag_data.tag_ids)):
        raise HTTPException(
            status_code=404,
            detail="One or more tags not found"
        )

     try:
        # Avoid duplicate associations
         existing_tag_ids = {
             tag.id for tag in expense.tags
         }

         for tag in tags:
            if tag.id not in existing_tag_ids:
                expense.tags.append(tag)

         await self.db.commit()
         await self.db.refresh(expense)

         return {
            "message": "Tags assigned successfully"
        }

     except Exception:
        await self.db.rollback()
        raise


            
    async def remove_tags(
        self,
        expense_id: int,
        tag_data: AssignTagsRequest,
        current_user
    ):
    # Find expense and eagerly load its tags
        result = await self.db.execute(
            select(Expense)
            .options(selectinload(Expense.tags))
            .where(
                Expense.id == expense_id,
                Expense.user_id == current_user.id
            )
    )

        expense = result.scalar_one_or_none()

        if not expense:
            raise HTTPException(
                status_code=404,
                detail="Expense not found"
            )

    # Verify that all requested tags belong to current user
        result = await self.db.execute(
            select(Tag).where(
                Tag.id.in_(tag_data.tag_ids),
                Tag.user_id == current_user.id
            )
        )

        tags = result.scalars().all()

        if len(tags) != len(set(tag_data.tag_ids)):
            raise HTTPException(
                status_code=404,
                detail="One or more tags not found"
            )

    # Remove selected associations
        existing_tag_ids = {
            tag.id for tag in expense.tags
        }

        for tag in tags:
            if tag.id in existing_tag_ids:
                expense.tags.remove(tag)

        try:
            await self.db.commit()

            return {
                "message": "Tags removed successfully"
            }

        except Exception:
            await self.db.rollback()
            raise
    async def remove_tags(
    self,
    expense_id: int,
    tag_data: AssignTagsRequest,
    current_user
):
    # Fetch expense and its existing tags
        result = await self.db.execute(
            select(Expense)
            .options(selectinload(Expense.tags))
            .where(
                Expense.id == expense_id,
                Expense.user_id == current_user.id
            )
        )

        expense = result.scalar_one_or_none()

        if not expense:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Expense not found"
            )

        # Fetch tags belonging to current user
        result = await self.db.execute(
            select(Tag).where(
                Tag.id.in_(tag_data.tag_ids),
                Tag.user_id == current_user.id
            )
        )

        tags = result.scalars().all()

        if len(tags) != len(set(tag_data.tag_ids)):
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="One or more tags not found"
            )

        # Remove associations
        existing_tag_ids = {
            tag.id for tag in expense.tags
        }

        for tag in tags:
            if tag.id in existing_tag_ids:
                expense.tags.remove(tag)

        try:
            await self.db.commit()

            return {
                "message": "Tags removed successfully"
            }

        except Exception:
            await self.db.rollback()
            raise

    async def get_all_expenses_with_tags(
        self,
        current_user,
        skip: int = 0,
        limit: int = 10
    ):
        result = await self.db.execute(
            select(Expense)
            .options(selectinload(Expense.tags))
            .where(Expense.user_id == current_user.id)
            .offset(skip)
            .limit(limit)
        )

        return result.scalars().all()