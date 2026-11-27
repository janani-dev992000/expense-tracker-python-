from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends

from expense_tracker.controllers.tag import TagController
from expense_tracker.database.connection import get_db


async def get_tag_controller(
    db: AsyncSession = Depends(get_db)
):
    return TagController(db)