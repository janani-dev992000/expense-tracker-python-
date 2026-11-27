
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from expense_tracker.models.category import Category
from expense_tracker.models.user import User
from expense_tracker.schemas.category import CategoryCreate,CategoryUpdate
from fastapi import HTTPException,status


class CategoryService:

    def __init__(self, db: AsyncSession):
        self.db = db

    async def create_category(
        self,
        category_data: CategoryCreate,
        current_user: User
    ) -> Category:

        category = Category(
            name=category_data.name,
            description=category_data.description,
            user_id=current_user.id
        )

        try:
            self.db.add(category)
            await self.db.commit()
            await self.db.refresh(category)

            return category

        except Exception:
            await self.db.rollback()
            raise


    async def get_all_categories(
            self,
            current_user:User,
            skip:int =0,
            limit:int=10
    ):
        result = await self.db.execute(
            select(Category)
            .where(Category.user_id  == current_user.id)
            .order_by(Category.id)
            .offset(skip)
            .limit(limit)
        )

        return result.scalars().all()

    async def get_category_by_id(self,category_id:int) -> Category:
        result = await self.db.execute(
            select(Category).where(
                Category.id == category_id
            )
        )

        category = result.scalar_one_or_none()

        if not category:
            raise HTTPException(status_code =404, detail ="Category not found")

        return category

    async def update_category(self,category_id : int ,category_data :CategoryUpdate) ->Category:
        category = await self.get_category_by_id(
            category_id=category_id
        )

        if category_data.name is not None:
            category.name = category_data.name

        if category_data.description is not None:
            category.description = category_data.description


        try:
            await self.db.commit()
            await self.db.refresh(category)
            return category

        except Exception:
            await self.db.rollback()
            raise

    async def category_delete(self,category_id:int):
        category = await self.get_category_by_id(category_id=category_id)

        try:
            await self.db.delete(category)
            await self.db.commit()

            return {
                "message":"Category deleted successfully"
            }
        except Exception:
            await self.db.rollback()
            raise