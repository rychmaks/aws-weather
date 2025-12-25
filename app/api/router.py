import logging

from fastapi import APIRouter, Depends, HTTPException, Query
from app.dependencies import get_weather_service
from app.services.weather import WeatherService
from app.core.exceptions import (
    CityNotFoundError,
    InvalidApiKeyError,
    RateLimitExceededError,
    ExternalApiError
)

router = APIRouter()


@router.get("/weather")
async def get_weather(
    city: str = Query(..., min_length=1, description="City name"),
    weather_service: WeatherService = Depends(get_weather_service)
):
    try:
        data, is_cached = await weather_service.get_weather(city)

        return {
            "source": "cache" if is_cached else "external_api",
            "data": data
        }

    except CityNotFoundError as e:
        raise HTTPException(status_code=404, detail=str(e))

    except InvalidApiKeyError as e:
        raise HTTPException(status_code=401, detail=str(e))

    except RateLimitExceededError as e:
        raise HTTPException(status_code=429, detail=str(e))

    except ExternalApiError as e:
        raise HTTPException(status_code=e.status_code, detail=e.message)

    except Exception as e:
        logging.exception("Unhandled error in weather endpoint")

        raise HTTPException(status_code=500, detail="Internal server error")
