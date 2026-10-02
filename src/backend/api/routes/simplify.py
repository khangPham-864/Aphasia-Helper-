import logging

from fastapi import APIRouter, HTTPException, status

from api.errors import map_exception
from contracts.simplification import SimplifyRequest, SimplifyResponse
from llm import get_llm_provider
from services.simplification_service import SimplificationService

logger = logging.getLogger("uvicorn.error")

router = APIRouter()


@router.post(
    "/simplify",
    response_model=SimplifyResponse,
    tags=["Translation"],
    status_code=status.HTTP_200_OK,
)
async def simplify_html(payload: SimplifyRequest):
    """
    Receives webpage HTML and returns aphasia-friendly HTML.
    This endpoint is stateless and does not store user data.
    """
    try:
        provider = get_llm_provider(payload.provider)
        service = SimplificationService(provider)
        
        return await service.simplify(payload)

    except Exception as e:
        error_status, error_detail = map_exception(e)
        logger.exception("Simplification error: %s: %s", type(e).__name__, str(e))
        raise HTTPException(status_code=error_status, detail=error_detail) from e