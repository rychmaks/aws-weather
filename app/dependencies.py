from fastapi import Depends
from app.clients.open_weather import OpenWeatherClient
from app.repositories.s3_storage import S3Repository
from app.repositories.dynamodb_database import DynamoDBRepository
from app.services.s3_cache import S3CacheService
from app.services.weather import WeatherService


def get_weather_client():
    return OpenWeatherClient()


def get_storage_repo():
    return S3Repository()


def get_db_repo():
    return DynamoDBRepository()


def get_cache_service(storage_repo=Depends(get_storage_repo)):
    return S3CacheService(storage=storage_repo)


def get_weather_service(
    client=Depends(get_weather_client),
    storage=Depends(get_storage_repo),
    db=Depends(get_db_repo),
    cache=Depends(get_cache_service)
):
    return WeatherService(
        weather_client=client,
        storage_repo=storage,
        db_repo=db,
        cache_service=cache
    )