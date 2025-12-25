import logging
from typing import Optional, Dict, Any

from app.core.config import settings
from app.services.abstract_cache import AbstractCacheService
from app.repositories.abstract_storage import AbstractStorageRepository

logger = logging.getLogger(__name__)


class S3CacheService(AbstractCacheService):
    def __init__(self, storage: AbstractStorageRepository):
        self.storage = storage
        self.cache_ttl = settings.CACHE_TTL

    async def get_cached_weather(self, city: str) -> Optional[Dict[str, Any]]:
        cache_key = f"cache/{city.lower()}_latest.json"

        logger.info(f"Getting cached weather for city: {city}")
        age = await self.storage.get_file_age(cache_key)

        if age is not None and age <= self.cache_ttl:
            logger.info(f"Found cached weather for city: {city}")
            return await self.storage.get_weather(cache_key)

        logger.info(f"Found no cached weather for city: {city}")

        return None

    async def set_weather_cache(self, city: str, data: Dict[str, Any]) -> None:
        cache_key = f"cache/{city.lower()}_latest.json"

        logger.info(f"Uploading weather for city: {city} into cache")
        await self.storage.upload_weather(cache_key, data)
