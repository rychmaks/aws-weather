import logging
import time
from typing import Dict, Any, Tuple
from app.repositories.abstract_storage import AbstractStorageRepository
from app.repositories.abstract_database import  AbstractDBRepository
from app.clients.abstract_weather import AbstractWeatherClient
from app.services.abstract_cache import AbstractCacheService

logger = logging.getLogger(__name__)


class WeatherService:
    def __init__(
            self,
            weather_client: AbstractWeatherClient,
            storage_repo: AbstractStorageRepository,
            db_repo: AbstractDBRepository,
            cache_service: AbstractCacheService
    ):
        self.weather_client = weather_client
        self.storage_repo = storage_repo
        self.db_repo = db_repo
        self.cache_service = cache_service

    async def get_weather(self, city: str) -> Tuple[Dict[str, Any], bool]:
        city_normalized = city.lower()

        # 1. Try to get from cache
        logger.info(f"Trying to get cached weather for city: {city}")
        cached_data = await self.cache_service.get_cached_weather(city_normalized)
        if cached_data:
            logger.info(f"Returning cached weather for city: {city}")
            return cached_data, True

        # 2. If no cache — fetch from API
        logger.info(f"No cached weather for city: {city}")
        logger.info(f"Fetching weather for city: {city}")
        fresh_data = await self.weather_client.fetch_weather(city_normalized)

        timestamp = int(time.time())
        history_key = f"history/{city_normalized}_{timestamp}.json"

        # 3. Save into storage
        logger.info(f"Uploading weather for city: {city} into storage")
        await self.storage_repo.upload_weather(history_key, fresh_data)

        # 4. Update cache
        logger.info(f"Updating weather cache for city: {city}")
        await self.cache_service.set_weather_cache(city_normalized, fresh_data)

        # 5. Log event
        logger.info(f"Logging weather for city: {city} into database")
        await self.db_repo.log_weather_event(
            city=city_normalized,
            timestamp=timestamp,
            s3_path=history_key
        )

        return fresh_data, False
