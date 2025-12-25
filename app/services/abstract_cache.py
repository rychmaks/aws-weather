from abc import ABC, abstractmethod
from typing import Optional, Dict, Any


class AbstractCacheService(ABC):
    @abstractmethod
    async def get_cached_weather(self, city: str) -> Optional[Dict[str, Any]]:
        """Get data from cache, if valid"""
        pass

    @abstractmethod
    async def set_weather_cache(self, city: str, data: Dict[str, Any]) -> None:
        """Update cache for given city"""
        pass
