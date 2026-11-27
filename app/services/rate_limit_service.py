
from app.interfaces.rate_limit_strategy import RateLimitStrategy
from app.models.rate_limit_result import RateLimitResult


class RateLimitService:

    def __init__(self, strategy):
        # Save the selected rate limiting strategy
        self.strategy = strategy

    def check_request(self, client_id, limit, window_seconds, current_time=None):

        # Check the request using the selected strategy
        result = self.strategy.check_request(
            client_id,
            limit,
            window_seconds,
            current_time
        )

        return result

    def reset_client(self, client_id):

        # Reset the client's request history
        self.strategy.reset_client(client_id)

    def get_algorithm_name(self):

        # Get the name of the selected algorithm
        return self.strategy.get_algorithm_name()
