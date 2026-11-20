
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from expense_tracker.models.category import Category
from expense_tracker.models.user import User
from expense_tracker.schemas.category import CategoryCreate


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