from fastapi import Depends
from sqlalchemy.ext.asyncio import AsyncSession

from expense_tracker.database.connection import get_db
from expense_tracker.controllers.expense import ExpenseController


def get_expense_controller(
    db: AsyncSession = Depends(get_db)
) -> ExpenseController:

    return ExpenseController(db)