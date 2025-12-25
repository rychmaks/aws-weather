import logging
import sys

from fastapi import FastAPI
from app.api.router import router as weather_router

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s [%(levelname)s] %(name)s: %(message)s",
    handlers=[
        logging.StreamHandler(sys.stdout)
    ]
)

app = FastAPI(title="Weather API Service")

app.include_router(weather_router)


@app.get("/health")
async def health_check():
    return {"status": "ok"}
