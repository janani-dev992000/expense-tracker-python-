from sqlalchemy.ext.asyncio import AsyncSession
from expense_tracker.services.category import CategoryService
from expense_tracker.models.user import User
from expense_tracker.schemas.category import CategoryCreate,CategoryUpdate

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
        
    async def get_all_categories(
    self,
    current_user: User,
    skip: int = 0,
    limit: int = 10
):
        return await self.category_service.get_all_categories(
        current_user=current_user,
        skip=skip,
        limit=limit
    )

    async def get_category_by_id(self,category_id):
        return await self.category_service.get_category_by_id(category_id = category_id)

    async def update_category(self, catergory_id:int,category_data :CategoryUpdate):
        return await self.category_service.update_category(category_id=catergory_id,category_data=category_data)

    async def delete_category(self,category_id):
        return await self.category_service.category_delete(category_id=category_id)