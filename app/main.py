
from fastapi import FastAPI, Header, Response, HTTPException

from app.implementations.fixed_window import FixedWindowStrategy
from app.implementations.sliding_window import SlidingWindowStrategy
from app.services.rate_limit_service import RateLimitService


app = FastAPI(title="API Rate Limiter")


# Rate limit settings
LIMIT = 5
WINDOW = 60


# Create strategies
fixed_strategy = FixedWindowStrategy()
sliding_strategy = SlidingWindowStrategy()


# Create services
fixed_service = RateLimitService(fixed_strategy)
sliding_service = RateLimitService(sliding_strategy)


# Common function to check rate limits
def check_rate_limit(service, client_id, response):

    result = service.check_request(client_id, LIMIT, WINDOW)

    # Add rate limit information to response headers
    response.headers["X-RateLimit-Limit"] = str(LIMIT)
    response.headers["X-RateLimit-Remaining"] = str(result.remaining)

    # Check whether the request is allowed
    if result.allowed == False:

        response.headers["Retry-After"] = str(result.retry_after)

        raise HTTPException(
            status_code=429,
            detail={
                "message": "Rate limit exceeded",
                "client_id": client_id,
                "retry_after": result.retry_after,
                "algorithm": result.algorithm
            }
        )

    # Return success response
    return {
        "status": "allowed",
        "client_id": client_id,
        "remaining": result.remaining,
        "algorithm": result.algorithm
    }


# Home endpoint
@app.get("/")
def home():

    return {
        "service": "API Rate Limiting Service",
        "endpoints": {
            "fixed_window": "/api/fixed",
            "sliding_window": "/api/sliding"
        }
    }


# Fixed Window endpoint
@app.get("/api/fixed")
def fixed_endpoint(
    response: Response,
    client_id: str = Header(default="default-client", alias="X-Client-ID")
):

    return check_rate_limit(fixed_service, client_id, response)


# Sliding Window endpoint
@app.get("/api/sliding")
def sliding_endpoint(
    response: Response,
    client_id: str = Header(default="default-client", alias="X-Client-ID")
):

    return check_rate_limit(sliding_service, client_id, response)
