from fastapi import APIRouter, status
from fastapi.responses import JSONResponse

from app.state import state

router = APIRouter()


@router.get("/health/live")
async def live() -> dict[str, str]:
    return {"status": "ok"}


@router.get("/health/ready")
@router.get("/health")
async def ready() -> JSONResponse:
    if state.real_mode and not state.model_loaded:
        return JSONResponse(
            status_code=status.HTTP_503_SERVICE_UNAVAILABLE,
            content={"status": "error", "model_loaded": False},
        )

    return JSONResponse(
        content={
            "status": "ok",
            "model_loaded": state.model_loaded,
            "modules": state.modules,
        }
    )
