from __future__ import annotations
from sqlalchemy import String,Numeric,DateTime,ForeignKey
from sqlalchemy.orm import mapped_column,Mapped,relationship
from datetime import datetime,timezone
from expense_tracker.database.connection import Base
from expense_tracker.models.expense_tag import expense_tags
from decimal import Decimal

class Expense(Base):
     __tablename__ = "expenses"

     id:Mapped[int]= mapped_column(primary_key=True)

     title:Mapped[str] = mapped_column(String(100),nullable=False)

     description: Mapped[str | None] = mapped_column(String(500), nullable=True)
     amount: Mapped[Decimal] = mapped_column(
        Numeric(12, 2),
        nullable=False
    )

     created_at: Mapped[datetime] = mapped_column(
    DateTime(timezone=True),
    default=lambda: datetime.now(timezone.utc),
    nullable=False
)
     
     user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

     user:Mapped["User"] = relationship(back_populates= "expenses")

     category_id: Mapped[int] = mapped_column(
     ForeignKey("categories.id"),
      nullable=False                                           
    )
     category: Mapped["Category"] = relationship(
        back_populates="expenses"
    )

     tags: Mapped[list["Tag"]] = relationship(
        secondary=expense_tags, #It tells SQLAlchemy which association table connects the two models.
        back_populates="expenses"
    )
     updated_at: Mapped[datetime] = mapped_column(
    DateTime(timezone=True),
    default=lambda: datetime.now(timezone.utc),
    onupdate=lambda: datetime.now(timezone.utc),
    nullable=False
)