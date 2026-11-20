
from __future__ import annotations
from sqlalchemy import String,ForeignKey
from sqlalchemy.orm import mapped_column,Mapped,relationship


from expense_tracker.database.connection import Base


class Profile(Base):

    __tablename__ = "profile"

    id:Mapped[int] = mapped_column(primary_key= True)




    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False, 
        unique=True #Without unique=True, multiple profiles could reference the same user.
    )
    phone:Mapped[str|None] = mapped_column(String(20))

    city:Mapped [str | None] = mapped_column(String(100))

    user: Mapped["User"] = relationship(
        back_populates="profile",
        uselist=False
    )
    #uselist -  This tells SQLAlchemy that user.profile is a single object rather than a list.