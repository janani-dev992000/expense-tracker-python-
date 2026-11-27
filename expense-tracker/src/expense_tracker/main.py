
from contextlib import asynccontextmanager

from fastapi import FastAPI

from expense_tracker.core.config import settings
from expense_tracker.database.redis import create_redis_client
from expense_tracker.routers.test_router import router as test_router
from expense_tracker.routers.category import router as category_router
from expense_tracker.routers.user_router import router as user_router
from expense_tracker.routers.expense import router as expense_router
from expense_tracker.routers import tag
from expense_tracker.middleware.logging import logging_middleware

@asynccontextmanager
async def lifespan(app: FastAPI):
    # Application startup
    redis_client = await create_redis_client()
    app.state.redis = redis_client

    yield

    # Application shutdown
    await redis_client.aclose()


app = FastAPI(
    title="Expense Tracker",
    description="API for managing personal income and expenses",
    version="1.0.0",
    lifespan=lifespan
)
app.middleware("http")(logging_middleware)

# Register routers
app.include_router(user_router)

app.include_router(
    category_router,
    prefix="/api/v1"
)

app.include_router(
    expense_router,
    prefix="/api/v1"
)

app.include_router(
    tag.router,
    prefix="/api/v1"
)

app.include_router(test_router, prefix="/api/v1")


@app.get("/")
async def root():
    return {
        "message": f"Welcome to {settings.APP_NAME}",
        "environment": settings.APP_ENV
    }


@app.get("/health")
async def health_check():
    return {
        "status": "healthy"
    }

