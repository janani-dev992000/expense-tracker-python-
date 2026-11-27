
from sqlalchemy.ext.asyncio import AsyncSession

from expense_tracker.services.tags import TagService
from expense_tracker.schemas.tag import TagCreate, TagUpdate


class TagController:
    def __init__(self, db: AsyncSession):
        self.tag_service = TagService(db)

    # CREATE TAG
    async def create_tag(
        self,
        tag_data: TagCreate,
        current_user
    ):
        return await self.tag_service.create_tag(
            tag_data,
            current_user
        )

    # GET ALL TAGS
    async def get_all_tags(
        self,
        current_user,
        skip: int = 0,
        limit: int = 10
    ):
        return await self.tag_service.get_all_tags(
            current_user,
            skip,
            limit
        )

    # GET TAG BY ID
    async def get_tag_by_id(
        self,
        tag_id: int,
        current_user
    ):
        return await self.tag_service.get_tag_by_id(
            tag_id,
            current_user
        )

    # UPDATE TAG
    async def update_tag(
        self,
        tag_id: int,
        tag_data: TagUpdate,
        current_user
    ):
        return await self.tag_service.update_tag(
            tag_id,
            tag_data,
            current_user
        )

    # DELETE TAG
    async def delete_tag(
        self,
        tag_id: int,
        current_user
    ):
        return await self.tag_service.delete_tag(
            tag_id,
            current_user
        )