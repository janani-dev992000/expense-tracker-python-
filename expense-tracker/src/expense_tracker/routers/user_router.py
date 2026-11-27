from fastapi import APIRouter ,Depends,status
from sqlalchemy.ext.asyncio import AsyncSession
from fastapi import Depends
from expense_tracker.dependencies.rate_limiter import rate_limit

from expense_tracker.database.connection import get_db
from expense_tracker.schemas.user import UserCreate, UserResponse,UserLogin,LoginResponse,UserListResponse
from expense_tracker.schemas.auth_schema import RefreshTokenRequest
from fastapi import Depends,Query
from expense_tracker.dependencies.auth import get_current_user
from expense_tracker.models.user import User
from expense_tracker.controllers.user_controller import UserController
from expense_tracker.dependencies.auth import require_role
from expense_tracker.schemas.user import UserUpdate
from expense_tracker.dependencies.auth import get_user_controller
router = APIRouter(prefix="/api/v1/users",tags=["Users"])
# prefix → common URL prefix for all routes inside this router.
# tags → groups these endpoints in Swagger UI.
@router.post("/register", dependencies=[Depends(rate_limit(3, 60))],response_model=UserResponse,status_code=status.HTTP_201_CREATED)

async def register_user(
    user_data:UserCreate,
    db:AsyncSession =Depends(get_db)
):
    controller = UserController(db)
    return await controller.register_user(user_data)

@router.post("login", dependencies=[Depends(rate_limit(5, 60))],response_model=LoginResponse,status_code=status.HTTP_200_OK)
async def login_user(
        user_data:UserLogin,
        db:AsyncSession =Depends(get_db)
):
    controller = UserController(db)
    return await controller.login_user(user_data)

@router.post("/refresh")
async def refresh_access_token(
    payload: RefreshTokenRequest,
    db: AsyncSession = Depends(get_db)
):
    controller = UserController(db)

    return await controller.refresh_access_token(
        refresh_token=payload.refresh_token
    )


@router.get("/me", response_model=UserResponse)
async def get_my_profile(
    current_user: User = Depends(get_current_user)
):
    return current_user

@router.get("/admin-only")
async def admin_only(
    current_user: User = Depends(require_role("admin"))
):
    return {
        "message": "Welcome Admin",
        "user": current_user.name,
        "role": current_user.role
    }

@router.put("/me", response_model=UserResponse)
async def update_my_profile(
    user_data: UserUpdate,
    current_user: User = Depends(get_current_user),
    controller: UserController = Depends(get_user_controller)
):
    return await controller.update_user(
        current_user=current_user,
        user_data=user_data
    )

@router.delete("/me")
async def delete_my_account(
    current_user:User =Depends(get_current_user),
    controller:UserController=Depends(get_user_controller)
):
    return await controller.delete_user(
        current_user=current_user
    )


@router.get("/",response_model = UserListResponse)
async def get_all_users(
    skip: int = Query(default=0, ge=0),
    limit: int = Query(default=10, ge=1, le=100),
    current_user: User = Depends(require_role("admin")),
    controller: UserController = Depends(get_user_controller)
):
    return await controller.get_all_users(
        skip=skip,
        limit=limit
    )
@router.get("/{user_id}", response_model=UserResponse)
async def get_user_by_id(
    user_id: int,
    current_user: User = Depends(require_role("admin")),
    controller: UserController = Depends(get_user_controller)
):
    return await controller.get_user_by_id(
        user_id=user_id
    )

