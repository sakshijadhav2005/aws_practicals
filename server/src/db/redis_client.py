import json
from typing import Optional, Any, Dict
from loguru import logger
import redis.asyncio as redis
from src.config import settings

class RedisClient:
    def __init__(self):
        self.client: Optional[redis.Redis] = None
        self._in_memory_cache: Dict[str, Any] = {}
        self._redis_available: Optional[bool] = None

    async def connect(self):
        if self._redis_available is False:
            return
        if not self.client:
            try:
                self.client = redis.from_url(settings.REDIS_URL, decode_responses=True, socket_connect_timeout=1)
                await self.client.ping()
                self._redis_available = True
            except Exception as e:
                logger.warning(f"Redis not available locally ({e}). Using in-memory cache fallback.")
                self._redis_available = False
                self.client = None

    async def close(self):
        if self.client:
            try:
                await self.client.close()
            except Exception:
                pass
            self.client = None

    async def get_cached_json(self, key: str) -> Optional[Any]:
        await self.connect()
        if self._redis_available and self.client:
            try:
                val = await self.client.get(key)
                if val:
                    try:
                        return json.loads(val)
                    except Exception:
                        return val
            except Exception:
                self._redis_available = False
        
        # In-memory fallback
        return self._in_memory_cache.get(key)

    async def set_cached_json(self, key: str, value: Any, expire_seconds: int = 3600):
        await self.connect()
        if self._redis_available and self.client:
            try:
                await self.client.set(key, json.dumps(value), ex=expire_seconds)
                return
            except Exception:
                self._redis_available = False
        
        # In-memory fallback
        self._in_memory_cache[key] = value

    async def publish_agent_event(self, session_id: str, event_data: dict):
        """Publish real-time agent updates for SSE/WebSocket subscribers."""
        await self.connect()
        if self._redis_available and self.client:
            try:
                channel = f"agent_events:{session_id}"
                await self.client.publish(channel, json.dumps(event_data))
            except Exception:
                self._redis_available = False

redis_client = RedisClient()
