from pydantic import BaseModel, ConfigDict, Field


class StrictModel(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True,
    )


class SimplifyRequest(StrictModel):
    text: str = Field(
        min_length=1,
        description="Full HTML fragment from document.body.innerHTML, or a text fragment",
    )


class SimplifyResponse(StrictModel):
    simplified: str = Field(
        description="Aphasia-friendly HTML only; no markdown fences and no commentary",
    )
