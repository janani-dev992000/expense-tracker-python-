from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession
from expense_tracker.database.connection import get_db
from expense_tracker.controllers.category_controller import CategoryController

def get_category_controller(
        db:AsyncSession = Depends(get_db)
) -> CategoryController:
    return CategoryController(db)