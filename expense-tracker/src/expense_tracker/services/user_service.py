from sqlalchemy import select,func
from sqlalchemy.ext.asyncio import AsyncSession
from datetime import datetime, timedelta, timezone

from fastapi import HTTPException,status
from expense_tracker.models.user import User
from expense_tracker.utils.password import hash_password
from expense_tracker.utils.password import verify_password
from expense_tracker.utils.refresh_token import generate_refresh_token ,hash_refresh_token
from expense_tracker.core.config import settings
from expense_tracker.models.refresh_token import RefreshToken

class UserService:
    def __init__(self,db:AsyncSession):
        self.db=db

    async def register_user(self,name:str,email:str,password:str):
        result =await self.db.execute(select(User).where(User.email == email))

        existing_user = result.scalar_one_or_none()

        if existing_user:
            raise HTTPException(status_code= 409 ,detail= "Email already registered")
        hashed_password = hash_password(password)   

        user =User(name =name,email= email,hashed_password = hashed_password)

        self.db.add(user)

        await self.db.commit()
        await self.db.refresh(user)

        return user


    async def login_user(self,email:str,password:str):
        result = await self.db.execute(select(User).where(User.email == email))

        user=result.scalar_one_or_none()

        if not user:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password")

        is_password_valid = verify_password(password,user.hashed_password)

        if not is_password_valid:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )
        return user 


    async def create_refresh_token(self,user_id:int) ->str:

        #generate refresh token
        refresh_token = generate_refresh_token()

        #hash the refresh token 
        token_hash= hash_refresh_token(refresh_token)

         # Calculate expiration
        expires_at = datetime.now(timezone.utc) + timedelta(
                days=settings.REFRESH_TOKEN_EXPIRE_DAYS
         )

        #create database record
        db_token = RefreshToken(
            user_id=user_id,
            token_hash=token_hash,
            expires_at=expires_at
        )


        try:
            self.db.add(db_token)
            await self.db.commit()

            return refresh_token

        except Exception:
            await self.db.rollback()
            raise


    async def refresh_access_token(self,refresh_token:str):
        token_hash = hash_refresh_token(refresh_token)

        result = await self.db.execute(
            select(RefreshToken).where(RefreshToken.token_hash == token_hash)
        )

        db_token = result.scalar_one_or_none()
        # 3. Validate token existence
        if not db_token:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid refresh token"
            )
        # 4. Check revocation
        if db_token.revoked_at is not None:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail= "Refresh token has been revoked"
            )
        # 5. Check expiration
        if db_token.expires_at <= datetime.now(timezone.utc):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail= "Refresh token expired"
            )

        return db_token

    async def update_user(self,current_user:User,name:str|None =None,email:str | None = None) -> User:
        if name is not None:
            current_user.name = name

        if email is not None:
            result = await self.db.execute(
                select(User).where(
                    User.email  == email,
                    User.id != current_user.id
                )
            )

            existing_user = result.scalar_one_or_none()


            if existing_user:
                raise HTTPException(status_code=409,detail="Email already registered")

            current_user.email = email


        try:
                await self.db.commit()
                await self.db.refresh(current_user)
                return current_user

        except Exception:
                await self.db.rollback()
                raise

    async def delete_user(self,current_user:User) -> None:
        try:
            await self.db.delete(current_user)
            await self.db.commit()

        except Exception:
            await self.db.rollback()
            raise

    async def get_all_users(
            self,
            skip:int =0,
            limit:int =10
    ):
        count_result =await self.db.execute(
            select(func.count()).select_from(User)
        )

        total =count_result.scalar_one()

        result = await self.db.execute(
            select(User)
            .order_by(User.id)
            .offset(skip)
            .limit(limit)
        )

        users= result.scalars().all()

        return {
            "total":total,
            "skip":skip,
            "limit":limit,
            "users":users
        }

    async def get_user_by_id(self, user_id: int) -> User:
        result = await self.db.execute(
            select(User).where(User.id == user_id)
        )

        user = result.scalar_one_or_none()

        if not user:
            raise HTTPException(
                status_code=404,
                detail="User not found"
            )

        return user

    