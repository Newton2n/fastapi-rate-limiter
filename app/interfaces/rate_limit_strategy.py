from abc import ABC, abstractmethod
from app.models.rate_limit_result import RateLimitResult


class RateLimitStrategy(ABC):
    #Abstract contract that all rate-limiting algorithms must follow.

    @abstractmethod
    def check_request(
        self,
        client_id: str,
        limit: int,
        window_seconds: int,
        current_time: float | None = None
    ) -> RateLimitResult:
        pass

    @abstractmethod
    def reset_client(self, client_id: str) -> None:
        pass

    @abstractmethod
    def get_algorithm_name(self) -> str:
        pass
