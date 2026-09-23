from fastapi import status

from api.errors import require
from contracts.simplification import SimplifyRequest, SimplifyResponse
from llm.base import LLMProvider


class SimplificationService:
    def __init__(self, provider: LLMProvider):
        self._provider = provider

    async def simplify(self, payload: SimplifyRequest) -> SimplifyResponse:
        require(
            bool(payload.text),
            status.HTTP_400_BAD_REQUEST,
            "No HTML provided for simplification.",
        )
        simplified = await self._provider.simplify(payload.text, payload.level)
        require(
            simplified is not None and simplified != "",
            status.HTTP_503_SERVICE_UNAVAILABLE,
            "Model response violated schema guardrails.",
        )
        return SimplifyResponse(simplified=simplified)
