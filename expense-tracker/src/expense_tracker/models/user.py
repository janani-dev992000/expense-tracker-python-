
from __future__ import annotations
from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column ,relationship

from expense_tracker.database.connection import Base


class User(Base):

    __tablename__ = "users"

    id:Mapped[int] = mapped_column(primary_key= True)
    name :Mapped[str] = mapped_column(String(100))

    email:Mapped[str] = mapped_column( String(235),
     unique = True ,nullable =False)

    hashed_password:Mapped[str]=mapped_column(String(255) , nullable= False)
    # One-to-One
    profile: Mapped["Profile"] = relationship(
    back_populates="user",
    uselist=False
    )
    # One-to-Many
    categories: Mapped[list["Category"]] = relationship(
        back_populates="user"
    )

    expenses: Mapped[list["Expense"]] = relationship(
        back_populates="user"
    )

    tags: Mapped[list["Tag"]] = relationship(back_populates="user")     


    refresh_tokens: Mapped[list["RefreshToken"]] = relationship(
        back_populates="user",
        cascade="all, delete-orphan"
    )

    role: Mapped[str] = mapped_column(
        String(20),
        default="user",
        nullable=False,
        
    )