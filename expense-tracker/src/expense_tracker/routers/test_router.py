from fastapi import APIRouter,Depends
from redis.asyncio import Redis
from expense_tracker.dependencies.redis import get_redis

router = APIRouter()

@router.get("/redis-test")
async def redis_test(
    redis:Redis = Depends(get_redis)
):
    await redis.set("expense_tracker_test","Redis connected")
    value = await redis.get("expense_tracker_test")

    return {
        "message":value
    }