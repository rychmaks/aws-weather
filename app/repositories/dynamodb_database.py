import aioboto3
from app.core.config import settings
from app.repositories.abstract_database import AbstractDBRepository


class DynamoDBRepository(AbstractDBRepository):
    def __init__(self):
        self.session = aioboto3.Session()
        self.table_name = settings.DYNAMODB_TABLE_NAME
        self.db_config = {
            "endpoint_url": settings.AWS_ENDPOINT_URL,
            "region_name": settings.AWS_REGION,
            "aws_access_key_id": settings.AWS_ACCESS_KEY_ID,
            "aws_secret_access_key": settings.AWS_SECRET_ACCESS_KEY,
        }

    async def log_weather_event(self, city: str, timestamp: int, s3_path: str) -> None:
        async with self.session.client("dynamodb", **self.db_config) as dynamodb:
            await dynamodb.put_item(
                TableName=self.table_name,
                Item={
                    "city": {"S": city.lower()},          # Partition Key
                    "timestamp": {"N": str(timestamp)},   # Sort Key
                    "s3_path": {"S": s3_path},
                }
            )
