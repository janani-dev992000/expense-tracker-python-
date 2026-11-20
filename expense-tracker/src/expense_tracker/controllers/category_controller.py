from sqlalchemy.ext.asyncio import AsyncSession
from expense_tracker.services.category import CategoryService
from expense_tracker.models.user import User
from expense_tracker.schemas.category import CategoryCreate

class CategoryController:
    def __init__(self,db:AsyncSession):
        self.category_service=CategoryService(db)

    async def create_category(
            self,
            category_data:CategoryCreate,
            current_user:User
    ):
        return await self.category_service.create_category(
            category_data=category_data,
            current_user=current_user
        )