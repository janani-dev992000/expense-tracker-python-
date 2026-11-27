
from __future__ import annotations

from sqlalchemy import String, ForeignKey, UniqueConstraint
from sqlalchemy.orm import Mapped, mapped_column, relationship

from expense_tracker.database.connection import Base
from expense_tracker.models.expense_tag import expense_tags


class Tag(Base):

    __tablename__ = "tags"

    __table_args__ = (
        UniqueConstraint(
            "user_id",
            "name",
            name="uq_tag_user_name"
        ),
    )

    id: Mapped[int] = mapped_column(primary_key=True)

    name: Mapped[str] = mapped_column(
        String(50),
        nullable=False
    )

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    expenses: Mapped[list["Expense"]] = relationship(
        secondary=expense_tags,
        back_populates="tags"
    )

    user: Mapped["User"] = relationship(
        back_populates="tags"
    )
