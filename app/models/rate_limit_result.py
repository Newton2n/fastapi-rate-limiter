class RateLimitResult:
    def __init__(self, allowed, remaining, retry_after, algorithm):

        self.allowed = allowed
        self.remaining = remaining
        self.retry_after = retry_after
        self.algorithm = algorithm
