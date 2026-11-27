import time

from fastapi import Request


async def logging_middleware(request: Request, call_next):

    # Record request start time
    start_time = time.perf_counter()

    # Log incoming request
    print(
        f"Incoming Request: "
        f"{request.method} {request.url.path}"
    )

    # Forward request to the next component
    response = await call_next(request)

    # Calculate processing time
    process_time = time.perf_counter() - start_time

    # Log response information
    print(
        f"Response Status: {response.status_code} | "
        f"Processing Time: {process_time:.4f} seconds"
    )

    return response