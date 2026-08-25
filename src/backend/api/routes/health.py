from fastapi import APIRouter

router = APIRouter()

@router.get("/", tags=["System"])
async def root_health_check():
    return {
        "status": "ok", 
        "mode": "stateless"
    }

@router.get("/health", tags=["System"])
async def health_check():
    """Lightweight health check on start that does not read or process any data."""
    return {
        "status": "ok",
        "mode": "stateless"
    }
