from __future__ import annotations
from sqlalchemy import String,ForeignKey
from sqlalchemy.orm import Mapped, mapped_column, relationship

from expense_tracker.database.connection import Base
from expense_tracker.models.expense_tag import expense_tags

class Tag(Base):

    __tablename__ = "tags"

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(50),
        unique=True,
        nullable=False
    )
    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )


    expenses: Mapped[list["Expense"]] = relationship(
        secondary=expense_tags, #It tells SQLAlchemy which association table connects the two models.
        back_populates="tags"
    )

    user: Mapped["User"] = relationship(
        back_populates="tags"
    )