import json
import aioboto3
from datetime import datetime, timezone
from typing import Optional, Dict, Any
from app.core.config import settings
from app.repositories.abstract_storage import AbstractStorageRepository


class S3Repository(AbstractStorageRepository):
    def __init__(self):
        self.session = aioboto3.Session()
        self.bucket_name = settings.S3_BUCKET_NAME

        self.s3_config = {
            "endpoint_url": settings.AWS_ENDPOINT_URL,
            "region_name": settings.AWS_REGION,
            "aws_access_key_id": settings.AWS_ACCESS_KEY_ID,
            "aws_secret_access_key": settings.AWS_SECRET_ACCESS_KEY,
        }

    async def upload_weather(self, key: str, data: Dict[str, Any]) -> None:
        async with self.session.client("s3", **self.s3_config) as s3:
            await s3.put_object(
                Bucket=self.bucket_name,
                Key=key,
                Body=json.dumps(data),
                ContentType="application/json"
            )

    async def get_weather(self, key: str) -> Optional[Dict[str, Any]]:
        async with self.session.client("s3", **self.s3_config) as s3:
            try:
                response = await s3.get_object(Bucket=self.bucket_name, Key=key)
                async with response["Body"] as stream:
                    return json.loads(await stream.read())
            except s3.exceptions.NoSuchKey:
                return None

    async def get_file_age(self, key: str) -> Optional[float]:
        async with self.session.client("s3", **self.s3_config) as s3:
            try:
                response = await s3.head_object(Bucket=self.bucket_name, Key=key)
                last_modified = response["LastModified"]
                age = (datetime.now(timezone.utc) - last_modified).total_seconds()
                return age
            except s3.exceptions.ClientError:
                return None
