import time

from fastapi import FastAPI, Request

from src.api.routes import router
from src.core.config import settings
from src.core.logger import setup_logger

logger = setup_logger()

app = FastAPI(title=settings.app_name, version=settings.app_version)
app.include_router(router)


@app.middleware("http")
async def log_requests(request: Request, call_next):
    start_time = time.perf_counter()
    response = await call_next(request)
    process_time_ms = (time.perf_counter() - start_time) * 1000
    logger.info(
        "%s %s -> %s (%.2f ms)",
        request.method,
        request.url.path,
        response.status_code,
        process_time_ms,
    )
    return response
