
import time

from app.interfaces.rate_limit_strategy import RateLimitStrategy
from app.models.rate_limit_result import RateLimitResult


class FixedWindowStrategy(RateLimitStrategy):
    
    # Implement the fixed window rate limiting algorithm.
    def __init__(self):
        self.storage = {}

    # Get the name of the algorithm.
    def get_algorithm_name(self):
        return "Fixed Window"

    # Reset the request history for a specific client.
    def reset_client(self, client_id):
        if client_id in self.storage:
            del self.storage[client_id]

    # Check whether a request is allowed based on the fixed window algorithm.
    def check_request(self, client_id, limit, window_seconds, current_time=None):

        # Get the current time
        if current_time is None:
            now = time.time()
        else:
            now = current_time

        # Find the current window's start and end time
        window_start = (now // window_seconds) * window_seconds
        window_end = window_start + window_seconds

        # Get this client's previous request timestamps
        timestamps = self.storage.get(client_id, [])

        # Remove timestamps from previous windows
        valid_timestamps = []

        for timestamp in timestamps:
            if timestamp >= window_start:
                valid_timestamps.append(timestamp)

        # Update the client's request history
        self.storage[client_id] = valid_timestamps

        # Check whether the client has reached the limit
        if len(valid_timestamps) < limit:

            # Allow the request and save its timestamp
            self.storage[client_id].append(now)

            remaining = limit - len(self.storage[client_id])

            return RateLimitResult(
                allowed=True,
                remaining=remaining,
                retry_after=0,
                algorithm=self.get_algorithm_name()
            )

        # Reject the request because the limit is reached
        retry_after = int(window_end - now)

        if retry_after < 1:
            retry_after = 1

        return RateLimitResult(
            allowed=False,
            remaining=0,
            retry_after=retry_after,
            algorithm=self.get_algorithm_name()
        )
