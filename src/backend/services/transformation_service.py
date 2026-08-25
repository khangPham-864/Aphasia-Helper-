from fastapi import status

from api.errors import require
from contracts.transformation import TransformationRequest, TransformationResponse
from providers.llm.base import LLMProvider


class TransformationService:
    def __init__(self, provider: LLMProvider):
        self._provider = provider

    async def transform(self, payload: TransformationRequest) -> TransformationResponse:
        require(bool(payload.blocks), status.HTTP_400_BAD_REQUEST, "No blocks provided for transformation.")

        input_ids = [block.block_id for block in payload.blocks]
        require(
            len(set(input_ids)) == len(input_ids),
            status.HTTP_400_BAD_REQUEST,
            "Every input block_id must be unique.",
        )

        parsed_response = await self._provider.transform(payload)
        require(
            parsed_response is not None,
            status.HTTP_502_BAD_GATEWAY,
            "Model response violated schema guardrails.",
        )

        output_ids = [block.block_id for block in parsed_response.blocks]
        require(
            output_ids == input_ids,
            status.HTTP_502_BAD_GATEWAY,
            "Model output block IDs did not match the input blocks.",
        )

        return TransformationResponse(blocks=parsed_response.blocks, compliance_passed=True)
