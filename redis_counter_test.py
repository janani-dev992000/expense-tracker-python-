import asyncio

from redis.asyncio import Redis


async def main():
    redis = Redis.from_url(
        "redis://localhost:6379/0",
        decode_responses=True
    )

    key = "test:login_attempts"

    # Clear old test data
    await redis.delete(key)

    for request_number in range(1, 8):

        count = await redis.incr(key)

        if count == 1:
            await redis.expire(key, 60)

        if count > 5:
            print(
                f"Request {request_number}: "
                "Rejected - Too Many Requests"
            )
        else:
            print(
                f"Request {request_number}: "
                f"Allowed - Count: {count}"
            )

    remaining_time = await redis.ttl(key)
    print(f"Remaining expiration: {remaining_time} seconds")

    await redis.aclose()


if __name__ == "__main__":
    asyncio.run(main())