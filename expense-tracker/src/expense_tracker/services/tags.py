
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import HTTPException, status

from expense_tracker.models.tags import Tag
from expense_tracker.schemas.tag import TagCreate, TagUpdate


class TagService:
    def __init__(self, db: AsyncSession):
        self.db = db

    # CREATE TAG
    async def create_tag(
        self,
        tag_data: TagCreate,
        current_user
    ):
        result = await self.db.execute(
            select(Tag).where(
                Tag.name == tag_data.name,
                Tag.user_id == current_user.id
            )
        )

        existing_tag = result.scalar_one_or_none()

        if existing_tag:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT,
                detail="Tag already exists"
            )

        new_tag = Tag(
            name=tag_data.name,
            user_id=current_user.id
        )

        self.db.add(new_tag)

        try:
            await self.db.commit()
            await self.db.refresh(new_tag)
            return new_tag

        except Exception:
            await self.db.rollback()
            raise

    # GET ALL TAGS
    async def get_all_tags(
        self,
        current_user,
        skip: int = 0,
        limit: int = 10
    ):
        result = await self.db.execute(
            select(Tag)
            .where(Tag.user_id == current_user.id)
            .offset(skip)
            .limit(limit)
        )

        return result.scalars().all()

    # GET TAG BY ID
    async def get_tag_by_id(
        self,
        tag_id: int,
        current_user
    ):
        result = await self.db.execute(
            select(Tag).where(
                Tag.id == tag_id,
                Tag.user_id == current_user.id
            )
        )

        tag = result.scalar_one_or_none()

        if not tag:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Tag not found"
            )

        return tag

    # UPDATE TAG
    async def update_tag(
        self,
        tag_id: int,
        tag_data: TagUpdate,
        current_user
    ):
        result = await self.db.execute(
            select(Tag).where(
                Tag.id == tag_id,
                Tag.user_id == current_user.id
            )
        )

        tag = result.scalar_one_or_none()

        if not tag:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Tag not found"
            )

        update_data = tag_data.model_dump(exclude_unset=True)

        if not update_data:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="No fields provided for update"
            )

        # Validate the new name only when supplied
        if "name" in update_data:
            new_name = update_data["name"]

            if new_name is None:
                raise HTTPException(
                    status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
                    detail="Tag name cannot be null"
                )

            duplicate_result = await self.db.execute(
                select(Tag).where(
                    Tag.name == new_name,
                    Tag.user_id == current_user.id,
                    Tag.id != tag_id
                )
            )

            if duplicate_result.scalar_one_or_none():
                raise HTTPException(
                    status_code=status.HTTP_409_CONFLICT,
                    detail="Tag already exists"
                )

        for field, value in update_data.items():
            setattr(tag, field, value)

        try:
            await self.db.commit()
            await self.db.refresh(tag)
            return tag

        except Exception:
            await self.db.rollback()
            raise

    # DELETE TAG
    async def delete_tag(
        self,
        tag_id: int,
        current_user
    ):
        result = await self.db.execute(
            select(Tag).where(
                Tag.id == tag_id,
                Tag.user_id == current_user.id
            )
        )

        tag = result.scalar_one_or_none()

        if not tag:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Tag not found"
            )

        try:
            await self.db.delete(tag)
            await self.db.commit()

            return {
                "message": "Tag deleted successfully"
            }

        except Exception:
            await self.db.rollback()
            raise
