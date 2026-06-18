import time
import logging
from fastapi import FastAPI, Request
from fastapi.middleware.cors import CORSMiddleware
from app.core.config import settings
from app.core.logging import setup_logging

# Initialize configuration and logging systems
setup_logging()
logger = logging.getLogger(__name__)

app = FastAPI(
    title=settings.PROJECT_NAME,
    openapi_url=f"{settings.API_V1_STR}/openapi.json",
    docs_url="/docs"
)

# CORS configuration to manage cross-origin browser access
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Adjust this configuration for production environments
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

@app.middleware("http")
async def trace_performance_middleware(request: Request, call_next):
    """Asynchronous middleware to log routing lifecycle metrics."""
    start_time = time.perf_counter()
    response = await call_next(request)
    duration = time.perf_counter() - start_time
    
    logger.info(
        f"HTTP Request Executed",
        extra={
            "http_method": request.method,
            "path": request.url.path,
            "latency_seconds": round(duration, 4),
            "status_code": response.status_code
        }
    )
    return response

@app.get("/health", tags=["System Observability"])
async def health_check():
    """Liveness check endpoint used by orchestration engines like Kubernetes."""
    return {
        "status": "healthy",
        "environment": settings.ENVIRONMENT,
        "service": settings.PROJECT_NAME
    }