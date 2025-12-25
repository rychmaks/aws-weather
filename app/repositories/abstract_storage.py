from abc import ABC, abstractmethod
from typing import Any, Dict, Optional


class AbstractStorageRepository(ABC):
    @abstractmethod
    async def upload_weather(self, key: str, data: Dict[str, Any]) -> None:
        """Upload JSON into storage"""
        pass

    @abstractmethod
    async def get_weather(self, key: str) -> Optional[Dict[str, Any]]:
        """Get data from storage"""
        pass

    @abstractmethod
    async def get_file_age(self, key: str) -> Optional[float]:
        """Get file age in seconds"""
        pass
