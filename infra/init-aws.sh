#!/bin/bash
echo "Initializing LocalStack resources using env variables..."

S3_BUCKET=${S3_BUCKET_NAME:-weather-data}
DYNAMO_TABLE=${DYNAMODB_TABLE_NAME:-weather-logs}

awslocal s3 mb "s3://$S3_BUCKET"

awslocal dynamodb create-table \
    --table-name "$DYNAMO_TABLE" \
    --attribute-definitions \
        AttributeName=city,AttributeType=S \
        AttributeName=timestamp,AttributeType=N \
    --key-schema \
        AttributeName=city,KeyType=HASH \
        AttributeName=timestamp,KeyType=RANGE \
    --provisioned-throughput ReadCapacityUnits=5,WriteCapacityUnits=5

echo "Resources '$S3_BUCKET' and '$DYNAMO_TABLE' created successfully!"