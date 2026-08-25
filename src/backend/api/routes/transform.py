import logging

from fastapi import APIRouter, HTTPException, status

from api.errors import map_exception
from contracts.transformation import TransformationRequest, TransformationResponse
from providers.llm import get_llm_provider
from services.transformation_service import TransformationService

logger = logging.getLogger("uvicorn.error")

router = APIRouter()
_transformation_service = TransformationService(get_llm_provider())


@router.post(
    "/api/v1/transform",
    response_model=TransformationResponse,
    tags=["Translation"],
    status_code=status.HTTP_200_OK
)
async def transform_web_content(payload: TransformationRequest):
    """
    Receives cleaned webpage text and returns aphasia-friendly UI data.
    This endpoint is stateless and does not store user data.
    """
    try:
        return await _transformation_service.transform(payload)

    except Exception as e:
        error_status, error_detail = map_exception(e)
        logger.exception("Transformation error: %s: %s", type(e).__name__, str(e))
        raise HTTPException(status_code=error_status, detail=error_detail) from e
