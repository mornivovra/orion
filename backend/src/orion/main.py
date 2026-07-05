from fastapi import FastAPI

from orion.api.health import router as health_router
from orion.config import get_settings


def create_app() -> FastAPI:
    settings = get_settings()
    app = FastAPI(
        title="Project Orion API",
        version="0.1.0",
        summary="Provider-independent Mail Operating System backend.",
    )
    app.state.settings = settings
    app.include_router(health_router)
    return app


app = create_app()
