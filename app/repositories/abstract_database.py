from abc import ABC, abstractmethod


class AbstractDBRepository(ABC):
    @abstractmethod
    async def log_weather_event(self, city: str, timestamp: int, s3_path: str) -> None:
        """Log event to database"""
        pass
