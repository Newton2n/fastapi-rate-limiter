
import time

from app.interfaces.rate_limit_strategy import RateLimitStrategy
from app.models.rate_limit_result import RateLimitResult


class SlidingWindowStrategy(RateLimitStrategy):

    # Implement the sliding window rate limiting algorithm.
    def __init__(self):
        self.storage = {}

    # Get the name of the algorithm.
    def get_algorithm_name(self):
        return "Sliding Window"

    # Reset the request history for a specific client.
    def reset_client(self, client_id):
        if client_id in self.storage:
            del self.storage[client_id]

    # Check whether a request is allowed based on the sliding window algorithm.
    def check_request(self, client_id, limit, window_seconds, current_time=None):

        # Get the current time
        if current_time is None:
            now = time.time()
        else:
            now = current_time

        # Calculate the starting time of the sliding window
        cutoff_time = now - window_seconds

        # Get previous request timestamps
        timestamps = self.storage.get(client_id, [])

        # Remove requests that are outside the current window
        valid_timestamps = []

        for timestamp in timestamps:
            if timestamp >= cutoff_time:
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
        earliest_timestamp = valid_timestamps[0]

        # Calculate when the earliest request expires
        time_until_slot_opens = (earliest_timestamp + window_seconds) - now

        retry_after = int(time_until_slot_opens) + 1

        if retry_after < 1:
            retry_after = 1

        return RateLimitResult(
            allowed=False,
            remaining=0,
            retry_after=retry_after,
            algorithm=self.get_algorithm_name()
        )
