from fastapi import APIRouter

router = APIRouter(prefix="/health", tags=["health"])


@router.get("/")
def health() -> dict[str, str]:
    """Health check endpoint to verify the API is running."""
    return {"status": "ok"}
