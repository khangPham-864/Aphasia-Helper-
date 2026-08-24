import os
import json
import logging
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from openai import (
    APIConnectionError,
    APIError,
    APIStatusError,
    APITimeoutError,
    AsyncOpenAI,
)

from schemas import (
    BulletPoint,
    ModelTransformationOutput,
    TransformedBlock,
    TransformationRequest,
    TransformationResponse,
)
from prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE

# For debugging
logger = logging.getLogger("uvicorn.error")

# Load environment variables
load_dotenv()

OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
if not OPENAI_API_KEY:
    raise RuntimeError("OPENAI_API_KEY is not set in environment variables.")

# Initialize the asynchronous OpenAI client
client = AsyncOpenAI(api_key=OPENAI_API_KEY)

app = FastAPI(
    title="Aphasia Web Translation Gateway",
    description="Stateless, Privacy-by-Design AI Gateway for real-time web UI transformation.",
    version="1.0.0"
)

# -------------------------------------------------------------
# Privacy & Cross-Origin Configuration (Privacy-by-Design & CORS)
# -------------------------------------------------------------
# Allow requests from the browser extension
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Extensions typically require a wildcard, or specify chrome-extension://<EXTENSION_ID>
    allow_credentials=False,  # Disable credential transmission to ensure statelessness
    allow_methods=["GET", "POST", "OPTIONS"],
    allow_headers=["Content-Type"],
)


class TransformationError(Exception):
    def __init__(self, status_code: int, detail: str):
        super().__init__(detail)
        self.status_code = status_code
        self.detail = detail


def require(condition: bool, status_code: int, detail: str):
    if not condition:
        raise TransformationError(status_code, detail)


def map_exception(e: Exception):
    if isinstance(e, TransformationError):
        return e.status_code, e.detail

    if isinstance(e, APIStatusError):
        return e.status_code, str(e)

    if isinstance(e, APITimeoutError):
        return status.HTTP_504_GATEWAY_TIMEOUT, "The transformation provider timed out."

    if isinstance(e, APIConnectionError):
        return status.HTTP_503_SERVICE_UNAVAILABLE, "The transformation provider could not be reached."

    if isinstance(e, APIError):
        return status.HTTP_502_BAD_GATEWAY, "The transformation provider returned an unusable response."

    return status.HTTP_500_INTERNAL_SERVER_ERROR, "An unexpected error occurred while reshaping the text."



@app.get("/", tags=["System"])
async def health_check():
    return {
        "status": "ok", 
        "mode": "stateless"
    }

@app.get("/health", tags=["System"])
async def health_check():
    """Lightweight health check on start that does not read or process any data."""
    return {
        "status": "ok",
        "mode": "stateless"
    }

async def mock_transform(payload: TransformationRequest) -> ModelTransformationOutput:
    transformed_blocks = [
        TransformedBlock(
            block_id=block.block_id,
            headline="Integration Test",
            bullet_points=[
                BulletPoint(
                    icon="[INFO]",
                    text=block.text
                )
            ],
            key_entities=[]
        )
        for block in payload.blocks
    ]

    return ModelTransformationOutput(blocks=transformed_blocks)


@app.post(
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
        require(bool(payload.blocks), status.HTTP_400_BAD_REQUEST, "No blocks provided for transformation.")

        input_ids = [block.block_id for block in payload.blocks]
        require(len(set(input_ids)) == len(input_ids), status.HTTP_400_BAD_REQUEST, "Every input block_id must be unique.")

        source_blocks = [block.model_dump() for block in payload.blocks]
        formatted_input = json.dumps(source_blocks, ensure_ascii=False)
        user_prompt = USER_PROMPT_TEMPLATE.format(input_text=formatted_input)

        # Live LLM transformation:
        # completion = await client.beta.chat.completions.parse(
        #     model="gpt-4o-mini",
        #     temperature=0.1,
        #     messages=[
        #         {"role": "system", "content": SYSTEM_PROMPT},
        #         {"role": "user", "content": user_prompt}
        #     ],
        #     response_format=ModelTransformationOutput,
        # )
        # parsed_response = completion.choices[0].message.parsed

        # Temporary mock transformation
        parsed_response = await mock_transform(payload)
        require(parsed_response is not None, status.HTTP_502_BAD_GATEWAY, "Model response violated schema guardrails.")

        output_ids = [block.block_id for block in parsed_response.blocks]
        require(output_ids == input_ids, status.HTTP_502_BAD_GATEWAY, "Model output block IDs did not match the input blocks.")

        return TransformationResponse(blocks=parsed_response.blocks, compliance_passed=True)

    except Exception as e:
        error_status, error_detail = map_exception(e)
        logger.exception("Transformation error: %s: %s", type(e).__name__, str(e))
        raise HTTPException(status_code=error_status, detail=error_detail) from e


if __name__ == "__main__":
    import uvicorn
    # Start the local development server
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)