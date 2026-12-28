"""Feature store client - Redis-backed online feature store."""

import logging
import json
import os
from typing import Dict, Any, Optional
import redis

logger = logging.getLogger(__name__)


class FeatureStoreClient:
    """Client for interacting with the feature store."""

    def __init__(
        self,
        host: str | None = None,
        port: int | None = None,
        db: int = 0,
    ):
        self.host = host or os.getenv("REDIS_HOST", "redis")
        self.port = port or int(os.getenv("REDIS_PORT", "6379"))
        self.db = db
        self._client: Optional[redis.Redis] = None

    @property
    def client(self) -> redis.Redis:
        """Lazy Redis connection."""
        if self._client is None:
            self._client = redis.Redis(host=self.host, port=self.port, db=self.db, decode_responses=True)
        return self._client

    def get_user_features(self, user_id: str) -> Dict[str, Any]:
        """Get features for a user from the online store."""
        key = f"user:{user_id}"
        data = self.client.get(key)
        if data:
            try:
                return json.loads(data)
            except json.JSONDecodeError:
                return {}
        return {}

    def get_item_features(self, item_id: str) -> Dict[str, Any]:
        """Get features for an item from the online store."""
        key = f"item:{item_id}"
        data = self.client.get(key)
        if data:
            try:
                return json.loads(data)
            except json.JSONDecodeError:
                return {}
        return {}

    def set_user_features(self, user_id: str, features: Dict[str, Any], ttl: int = 3600) -> None:
        """Set features for a user with optional TTL."""
        key = f"user:{user_id}"
        self.client.setex(key, ttl, json.dumps(features))

    def set_item_features(self, item_id: str, features: Dict[str, Any], ttl: int = 3600) -> None:
        """Set features for an item with optional TTL."""
        key = f"item:{item_id}"
        self.client.setex(key, ttl, json.dumps(features))


# Singleton instance
feature_store = FeatureStoreClient()