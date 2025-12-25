import httpx
import logging
from typing import Dict, Any
from app.core.config import settings
from app.clients.abstract_weather import AbstractWeatherClient
from app.core.exceptions import (
    CityNotFoundError,
    InvalidApiKeyError,
    RateLimitExceededError,
    ExternalApiError
)

logger = logging.getLogger(__name__)


class OpenWeatherClient(AbstractWeatherClient):
    def __init__(self):
        self.base_url = settings.OPENWEATHER_API_URL
        self.api_key = settings.OPENWEATHER_API_KEY

    async def fetch_weather(self, city: str) -> Dict[str, Any]:
        async with httpx.AsyncClient() as client:
            try:
                params = {"q": city, "appid": self.api_key, "units": settings.OPENWEATHER_UNITS}
                response = await client.get(self.base_url, params=params, timeout=10.0)

                if response.status_code == 200:
                    return response.json()

                if response.status_code == 404:
                    raise CityNotFoundError(f"City '{city}' not found in OpenWeatherMap")

                if response.status_code == 401:
                    logger.error("Invalid OpenWeather API Key")
                    raise InvalidApiKeyError("External API authentication failed")

                if response.status_code == 429:
                    logger.warning("Rate limit exceeded for OpenWeather API")
                    raise RateLimitExceededError("Too many requests to weather service")

                response.raise_for_status()

            except httpx.HTTPStatusError as e:
                logger.error(f"External API error: {e.response.status_code} - {e.response.text}")
                raise ExternalApiError(
                    message="Unexpected error from weather provider",
                    status_code=e.response.status_code
                )
            except httpx.RequestError as e:
                logger.error(f"Network error while connecting to OpenWeather: {e}")
                raise ExternalApiError(message="Weather provider is unreachable", status_code=503)
