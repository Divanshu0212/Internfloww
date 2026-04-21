import re
import json
import os
import logging
from typing import Optional

import redis

logger = logging.getLogger(__name__)

_redis_client: Optional[redis.Redis] = None


def get_redis() -> Optional[redis.Redis]:
    """Get Redis client instance."""
    global _redis_client
    if _redis_client is None:
        redis_url = os.environ.get('REDIS_URL', 'redis://redis:6379/3')
        try:
            _redis_client = redis.from_url(redis_url)
            _redis_client.ping()
        except Exception as e:
            logger.warning(f"Redis not available: {e}")
            _redis_client = None
    return _redis_client


async def get_cached_score(cache_key: str) -> Optional[dict]:
    """Get a cached match score."""
    r = get_redis()
    if r is None:
        return None
    try:
        data = r.get(cache_key)
        if data:
            return json.loads(data)
    except Exception:
        pass
    return None


async def cache_score(cache_key: str, data: dict, ttl: int = 3600):
    """Cache a match score."""
    r = get_redis()
    if r is None:
        return
    try:
        r.setex(cache_key, ttl, json.dumps(data, default=str))
    except Exception:
        pass
