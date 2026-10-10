import time
from typing import Tuple
from src.db.redis_client import redis_client

class RedisTokenBucketRateLimiter:
    """Token Bucket rate limiter ensuring research API usage stays within quota."""

    def __init__(self, capacity: int = 60, refill_rate_per_sec: float = 1.0):
        self.capacity = capacity
        self.refill_rate = refill_rate_per_sec

    async def check_rate_limit(self, client_id: str) -> Tuple[bool, int]:
        """Returns (is_allowed, remaining_tokens)."""
        try:
            await redis_client.connect()
            key = f"rate_limit:{client_id}"
            current_time = time.time()

            data = await redis_client.get_cached_json(key)
            if not data:
                tokens = self.capacity - 1
                last_update = current_time
            else:
                tokens = data.get("tokens", self.capacity)
                last_update = data.get("last_update", current_time)

                # Refill tokens
                delta = current_time - last_update
                tokens = min(self.capacity, tokens + (delta * self.refill_rate))

            if tokens >= 1:
                tokens -= 1
                await redis_client.set_cached_json(key, {"tokens": tokens, "last_update": current_time}, expire_seconds=300)
                return True, int(tokens)
            else:
                return False, 0
        except Exception:
            # Fallback permit in offline environments
            return True, self.capacity

rate_limiter = RedisTokenBucketRateLimiter()
