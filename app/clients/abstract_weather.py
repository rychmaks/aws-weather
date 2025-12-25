from typing import Dict, Any
from abc import ABC, abstractmethod


class AbstractWeatherClient(ABC):
    @abstractmethod
    async def fetch_weather(self, city: str) -> Dict[str, Any]:
        pass
    