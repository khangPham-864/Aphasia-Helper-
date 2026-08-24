from typing import List, Literal, Optional
from pydantic import (
    BaseModel,
    ConfigDict,
    Field,
    field_validator,
)

# Base model for rejecting undeclared fields and removing surrounding whitespace
class StrictModel(BaseModel):
    model_config = ConfigDict(
        extra="forbid",
        str_strip_whitespace=True
    )

# Single original content block received from the frontend
class SourceBlock(StrictModel):
    block_id: str = Field(
        min_length=1,
        description="A unique identifier assigned to the original DOM element"
    )
    element_type: Literal[
        "heading",
        "paragraph",
        "list_item",
        "link",
        "button",
        "image_alt"
    ] = Field(description="The semantic type of the extracted webpage element")
    text: str = Field(
        min_length=1,
        description="The cleaned visible text extracted from the DOM element"
    )

# Single bullet point
class BulletPoint(StrictModel):
    icon: Literal[
        "[INFO]",
        "[WARNING]",
        "[TIME]",
        "[PERSON]",
        "[LOCATION]",
        "[ACTION]",
        "[MONEY]"
    ] = Field(description="A semantic icon label that best represents the bullet point, " \
        "such as [INFO], [WARNING], [TIME], [PERSON], [LOCATION], [ACTION], or [MONEY]")
    text: str = Field(description="A concise, active-voice, single-sentence statement of the core fact, " \
                "preserving all key proper nouns and data from the original text.")

# Single transformed content block (corresponding to an original webpage block)
class TransformedBlock(StrictModel):
    block_id: str = Field(description="The exact block_id copied from the corresponding input block")
    headline: str = Field(description="A concise core topic for the block (no more than 6 words)")
    bullet_points: List[BulletPoint] = Field(description="A hierarchical list of decomposed key points")
    key_entities: List[str] = Field(description="Extracted key proper nouns, terms, dates, "
                                "or numbers to avoid information loss")

# Structured output returned by the LLM to the backend
class ModelTransformationOutput(StrictModel):
    blocks: List[TransformedBlock] = Field(description="The ordered list of transformed content blocks")

# Final response returned by the backend to the frontend
class TransformationResponse(StrictModel):
    blocks: List[TransformedBlock] = Field(description="The ordered list of validated transformed content blocks")
    compliance_passed: bool = Field(description="Guardrail validation flag set by the backend " \
                                "after validating the model output")

# Request body sent by the frontend
class TransformationRequest(StrictModel):
    url_domain: Optional[str] = Field(
        None,
        description="Source hostname only, such as mail.google.com; no URL path or query"
    )
    blocks: List[SourceBlock] = Field(description="An ordered list of original webpage blocks " \
                                    "containing block_id, element_type, and text")

    @field_validator("url_domain")
    @classmethod
    def require_hostname_only(cls, value):
        if value is not None and any(part in value for part in ("://", "/", "?", "#")):
            raise ValueError("url_domain must contain a hostname only")
        return value