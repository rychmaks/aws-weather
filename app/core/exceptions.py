class WeatherError(Exception):
    """Base class for exceptions in this module."""
    pass


class CityNotFoundError(WeatherError):
    """404: City not found"""
    pass


class InvalidApiKeyError(WeatherError):
    """401: Authentication error"""
    pass


class RateLimitExceededError(WeatherError):
    """429: Rate limit exceeded"""
    pass


class ExternalApiError(WeatherError):
    """5xx or other errors"""
    def __init__(self, message: str, status_code: int):
        self.message = message
        self.status_code = status_code
        super().__init__(self.message)
