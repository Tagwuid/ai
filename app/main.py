from collections.abc import AsyncIterator
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import analyze, health, live
from app.config import load_settings
from app.state import state


@asynccontextmanager
async def lifespan(_: FastAPI) -> AsyncIterator[None]:
    settings = load_settings()
    state.real_mode = settings.mode == "real"
    try:
        yield
    finally:
        state.real_mode = False


app = FastAPI(title="Tagwuid AI", lifespan=lifespan)
app.include_router(health.router)
app.include_router(live.router)
app.include_router(analyze.router)
