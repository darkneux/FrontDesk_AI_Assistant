from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import JSONResponse

from app.core.config import get_settings
from app.core.database import init_db, close_db
from app.core.cache import close_redis
from app.core.logging import setup_logging, get_logger
from app.core.exceptions import BaseAPIException
from app.core.events import event_dispatcher
from app.core.notifications.console_notifier import ConsoleNotifier
from app.api.middleware.auth import AuthMiddleware
from app.api.middleware.error_handler import (
    exception_handler,
    validation_exception_handler,
    http_exception_handler,
    generic_exception_handler
)
from app.api.v1.routes import auth, knowledge, requests
from app.api.v1.routes import analytics
from fastapi.exceptions import RequestValidationError
from starlette.exceptions import HTTPException as StarletteHTTPException

settings = get_settings()
setup_logging()


@asynccontextmanager
async def lifespan(app: FastAPI):
    setup_logging()
    logger = get_logger(__name__)
    logger.info("Starting FrontDesk AI application...")
    
    await init_db()
    logger.info("Database initialized")
    
    console_notifier = ConsoleNotifier()
    event_dispatcher.subscribe(console_notifier.send)
    logger.info("Notification system initialized")
    
    yield
    
    logger.info("Shutting down application...")
    await close_db()
    await close_redis()
    logger.info("Application shut down complete")


def create_app() -> FastAPI:
    app = FastAPI(
        title=settings.APP_NAME,
        version=settings.APP_VERSION,
        description="AI-Powered Voice Receptionist System",
        debug=settings.DEBUG,
        lifespan=lifespan
    )
    
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.CORS_ORIGINS,
        allow_credentials=settings.CORS_ALLOW_CREDENTIALS,
        allow_methods=settings.CORS_ALLOW_METHODS,
        allow_headers=settings.CORS_ALLOW_HEADERS,
    )
    
    app.add_middleware(AuthMiddleware)
    
    app.add_exception_handler(BaseAPIException, exception_handler)
    app.add_exception_handler(RequestValidationError, validation_exception_handler)
    app.add_exception_handler(StarletteHTTPException, http_exception_handler)
    app.add_exception_handler(Exception, generic_exception_handler)
    
    @app.get("/health")
    async def health_check():
        return JSONResponse(
            content={
                "status": "healthy",
                "app": settings.APP_NAME,
                "version": settings.APP_VERSION
            }
        )
    
    app.include_router(auth.router, prefix=settings.API_V1_PREFIX)
    app.include_router(knowledge.router, prefix=settings.API_V1_PREFIX)
    app.include_router(requests.router, prefix=settings.API_V1_PREFIX)
    app.include_router(analytics.router, prefix=settings.API_V1_PREFIX)
    
    return app


app = create_app()


if __name__ == "__main__":
    import uvicorn
    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG
    )
