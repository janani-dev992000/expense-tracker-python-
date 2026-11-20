from fastapi import FastAPI
from expense_tracker.core.config import settings
from expense_tracker.routers.category import router as category_router
from  expense_tracker.routers.user_router import router as user_router
app =FastAPI(
    title= "Expensive tracker",
    description="API for managing personal income and expenses ",
    version="1.0.0"
)
app.include_router(user_router)
app.include_router(
    category_router,
    prefix="/api/v1"
)

@app.get("/")
async def root():
       return {
        "message": f"Welcome to {settings.APP_NAME}",
        "environment": settings.APP_ENV
    }

@app.get("/health")
async def health_check():
    return { "status" : "healthy"} 

