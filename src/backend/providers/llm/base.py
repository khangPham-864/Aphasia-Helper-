from typing import Protocol

from contracts.transformation import (
    ModelTransformationOutput,
    TransformationRequest,
)


class LLMProvider(Protocol):
    async def transform(
        self,
        request: TransformationRequest,
    ) -> ModelTransformationOutput:
        ...
