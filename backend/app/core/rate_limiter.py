from collections import defaultdict, deque
from threading import Lock
from time import monotonic


class InMemoryRateLimiter:
    def __init__(self) -> None:
        self._attempts: dict[str, deque[float]] = defaultdict(deque)
        self._lock = Lock()

    def get_retry_after(
        self,
        key: str,
        limit: int,
        window_seconds: int,
    ) -> int | None:
        now = monotonic()
        window_start = now - window_seconds

        with self._lock:
            attempts = self._attempts[key]

            while attempts and attempts[0] <= window_start:
                attempts.popleft()

            if len(attempts) >= limit:
                return max(
                    1,
                    int(attempts[0] + window_seconds - now) + 1,
                )

            return None

    def record(self, key: str) -> None:
        with self._lock:
            self._attempts[key].append(monotonic())


rate_limiter = InMemoryRateLimiter()