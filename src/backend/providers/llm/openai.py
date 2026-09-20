import json

from openai import AsyncOpenAI

from contracts.transformation import (
    ModelTransformationOutput,
    TransformationRequest,
)
from prompts.simplification import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE


class OpenAILLMProvider:
    def __init__(self, api_key: str | None = None):
        if not api_key:
            raise RuntimeError("OPENAI_API_KEY is not set in environment variables.")
        self._client = AsyncOpenAI(api_key=api_key)

    async def transform(
        self,
        request: TransformationRequest,
    ) -> ModelTransformationOutput:
        source_blocks = [block.model_dump() for block in request.blocks]
        formatted_input = json.dumps(source_blocks, ensure_ascii=False)
        user_prompt = USER_PROMPT_TEMPLATE.format(input_text=formatted_input)

        completion = await self._client.beta.chat.completions.parse(
            model="gpt-4o-mini",
            temperature=0.1,
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt},
            ],
            response_format=ModelTransformationOutput,
        )
        return completion.choices[0].message.parsed
