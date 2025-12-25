# Weather API Service (FastAPI + LocalStack)

An asynchronous weather service built with FastAPI that fetches data from OpenWeatherMap and integrates AWS-like services (S3 and DynamoDB) for persistent storage and optimized caching.

## 🌟 Key Features

* **Full Asynchronous Flow:** Powered by `httpx` for external API calls and `aioboto3` for non-blocking AWS interactions.
* **Clean Architecture:** Strict separation of layers (API -> Services -> Repositories) ensuring high maintainability.
* **Smart Metadata Caching:** Implements S3-based caching using `HEAD` requests to verify TTL (Time-To-Live) without downloading the full object, significantly reducing latency and egress costs.
* **Infrastructure as Code:** Automated provisioning of S3 buckets and DynamoDB tables via Docker Compose and LocalStack initialization scripts.
* **Custom Error Handling:** A dedicated exception hierarchy to handle external API states (404 Not Found, 429 Rate Limits, 5xx Server Errors) gracefully.

---

## 🛠 Tech Stack

* **Framework:** FastAPI
* **Runtime:** Python 3.11+
* **External API:** OpenWeatherMap
* **Cloud Simulation:** LocalStack (S3, DynamoDB)
* **Client Libraries:** `aioboto3`, `httpx`, `pydantic-settings`
* **Server:** Uvicorn

---

## 🚀 Quick Start

### 1. Environment Configuration

Create a `.env` file in the project root directory. You will need a valid API key from OpenWeatherMap:

```env
# API Configuration
OPENWEATHER_API_KEY=your_api_key_here
OPENWEATHER_API_URL=https://api.openweathermap.org/data/2.5/weather
OPENWEATHER_UNITS=metric

# AWS / LocalStack Configuration
AWS_REGION=us-east-1
AWS_ACCESS_KEY_ID=test
AWS_SECRET_ACCESS_KEY=test
AWS_ENDPOINT_URL=http://localhost:4566

# Storage Configuration
S3_BUCKET_NAME=weather-data
DYNAMODB_TABLE_NAME=weather-logs

# General Settings
CACHE_TTL=300
```

---

### 2. Run with Docker Compose
The project is fully containerized and will set up the environment automatically:


```bash
docker compose up --build
```
The API will be available at: http://localhost:8000.
Check the OpenAPI docs at: http://localhost:8000/docs.

---

## 📡 API Usage
### Get Weather Data
#### Endpoint: GET /weather
#### Query Parameters:
| Parameter | Type   | Required | Description                      |
|-----------|--------|----------|----------------------------------|
| city      | string | Yes      | Name of the city (min length: 1) |

#### Sample Request:
```Bash
curl "http://localhost:8000/weather?city=London"
```

#### Sample Response:
```JSON
{
  "source": "external_api",
  "data": {
    "coord": {
      "lon": -0.1257,
      "lat": 51.5085
    },
    "weather": [
      {
        "id": 800,
        "main": "Clear",
        "description": "clear sky",
        "icon": "01d"
      }
    ],
    "base": "stations",
    "main": {
      "temp": 4.87,
      "feels_like": 0.87,
      "temp_min": 3.95,
      "temp_max": 5.56,
      "pressure": 1029,
      "humidity": 61,
      "sea_level": 1029,
      "grnd_level": 1024
    },
    "visibility": 10000,
    "wind": {
      "speed": 5.66,
      "deg": 60,
      "gust": 11.32
    },
    "clouds": {
      "all": 0
    },
    "dt": 1766660375,
    "sys": {
      "type": 2,
      "id": 268730,
      "country": "GB",
      "sunrise": 1766649929,
      "sunset": 1766678134
    },
    "timezone": 0,
    "id": 2643743,
    "name": "London",
    "cod": 200
  }
}
```

---

## 🏗 Caching & Persistence Strategy
#### This service follows a high-performance caching pattern using S3:

1. Cache Look-up: Upon request, the service performs an s3.head_object check for cache/{city}_latest.json.

2. TTL Validation: It checks the LastModified attribute. If current_time - LastModified <= 300s, the data is served from S3.

3. Cache Miss: If the file is missing or expired, it fetches fresh data from OpenWeatherMap.

4. Data Persistence:

   * History: Every fetch is archived as history/{city}_{timestamp}.json.

   * Cache Pointer: The {city}_latest.json is updated to act as the current cache.

   * Event Logging: Transaction details (City, Timestamp, S3 Path) are asynchronously logged to DynamoDB.

---

## 📂 Project Structure

```Plaintext
.
├── app/
│   ├── api/            # Route handlers and Dependency Injection
│   ├── core/           # Configuration and Exceptions
│   ├── repositories/   # Abstract repositories and clients (Contracts)
│   ├── clients/        # Weather Client implementations
│   ├── services/       # Business logic (Orchestration & Cache Logic)
│   ├── dependencies/   # Project dependencies
│   └── main.py         # FastAPI Entry Point
├── infra/              # LocalStack initialization scripts (ready.d)
├── docker-compose.yml
├── Dockerfile
├── .env
├── README.md
└── requirements.txt
```