from fastapi import APIRouter

from app.core.config import get_settings

router = APIRouter(tags=["health"])


@router.get("/health", summary="API liveness check")
def health_check() -> dict[str, str]:
    """Confirm that the API process is responding.

    This is a liveness check only; it does not claim that database,
    market-data or broker dependencies are ready.
    """
    settings = get_settings()
    return {
        "status": "ok",
        "service": settings.app_name,
        "version": settings.app_version,
        "environment": settings.environment,
    }
