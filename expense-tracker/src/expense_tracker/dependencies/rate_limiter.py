from fastapi import Depends, HTTPException, Request
from redis.asyncio import Redis

from expense_tracker.dependencies.redis import get_redis


RATE_LIMIT_SCRIPT = """
local current = redis.call('INCR', KEYS[1])

if current == 1 then
    redis.call('EXPIRE', KEYS[1], ARGV[1])
end

local ttl = redis.call('TTL', KEYS[1])

return {current, ttl}
"""


def rate_limit(max_requests: int, window_seconds: int):

    async def limiter(
        request: Request,
        redis: Redis = Depends(get_redis)
    ):

        client_ip = (
            request.client.host
            if request.client
            else "unknown"
        )

        key = (
            f"rate_limit:{request.method}:"
            f"{request.url.path}:{client_ip}"
        )

        count, ttl = await redis.eval(
            RATE_LIMIT_SCRIPT,
            1,
            key,
            window_seconds
        )



        if count > max_requests:
            raise HTTPException(
                status_code=429,
                detail="Too many requests. Please try again later.",
                headers={
                    "Retry-After": str(max(ttl, 0))
                }
            )

    return limiter
