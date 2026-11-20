from sqlalchemy.ext.asyncio import AsyncSession

from expense_tracker.schemas.user import (UserCreate ,UserLogin)
from expense_tracker.services.user_service import UserService
from expense_tracker.utils.jwt import create_access_token
from expense_tracker.schemas.user import UserUpdate
from expense_tracker.models.user import User
from expense_tracker.schemas.user import UserUpdate
class UserController:
    def __init__(self,db:AsyncSession):
        self.user_service = UserService(db)

    async def register_user(self,user_data:UserCreate):
        user =await self.user_service.register_user(
            name=user_data.name,
            email=user_data.email,
            password=user_data.password
        )  

        return user

    async def login_user(self,user_data:UserLogin):
        user = await self.user_service.login_user(
            email = user_data.email,
            password= user_data.password
        )

        access_token = create_access_token(user_id=user.id)

        refresh_token = await self.user_service.create_refresh_token(user_id=user.id)

        return {
            "access_token": access_token,
            "refresh_token":refresh_token,
            "token_type" :"bearer",
            "user":user
        }
    async def refresh_access_token(self, refresh_token: str):

        return await self.user_service.rotate_refresh_token(
        refresh_token=refresh_token
    )


    async def update_user(
            self,
            current_user:User,
            user_data:UserUpdate
    ):
        return await  self.user_service.update_user(
            current_user=current_user,
            name= user_data.name,
            email=user_data.email
        )

    async def delete_user(self,current_user:User):
        await self.user_service.delete_user(
            current_user=current_user
        )

        return {
            "message":"User account deleted successfully"
        }

    async def get_all_users(
            self,
            skip:int=0,
            limit:int =10
    ):
        return await self.user_service.get_all_users(
            skip=skip,
            limit=limit
        )

    async def get_user_by_id(self, user_id: int):
        return await self.user_service.get_user_by_id(
        user_id=user_id
    )