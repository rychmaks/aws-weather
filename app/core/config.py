from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    OPENWEATHER_API_KEY: str
    OPENWEATHER_API_URL: str
    OPENWEATHER_UNITS: str

    AWS_REGION: str = "us-east-1"
    AWS_ACCESS_KEY_ID: str
    AWS_SECRET_ACCESS_KEY: str
    AWS_ENDPOINT_URL: str | None = None

    S3_BUCKET_NAME: str = "weather-data"
    DYNAMODB_TABLE_NAME: str = "weather-logs"

    CACHE_TTL: int

    model_config = SettingsConfigDict(env_file=".env")


settings = Settings()