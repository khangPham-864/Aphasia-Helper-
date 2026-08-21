from pydantic import BaseModel, Field
from typing import List, Optional

# Single bullet point
class BulletPoint(BaseModel):
    icon: str = Field(
        description="A semantic icon label that best represents the bullet point, such as [INFO], [WARNING], [TIME], [PERSON], [LOCATION], [ACTION], or [MONEY]"
    )
    text: str = Field(
        description="A concise, active-voice, single-sentence statement of the core fact, preserving all key proper nouns and data from the original text."
    )

# Single transformed content block (corresponding to a paragraph or section on the webpage)
class TransformedBlock(BaseModel):
    block_id: str = Field(description="A unique identifier for the paragraph or content block")
    headline: str = Field(description="A concise core topic for the block (no more than 6 words)")
    bullet_points: List[BulletPoint] = Field(description="A hierarchical list of decomposed key points")
    key_entities: List[str] = Field(
        default_factory=list, 
        description="Extracted key proper nouns, terms, or numbers to avoid information loss"
    )

# Final response returned to the frontend
class TransformationResponse(BaseModel):
    blocks: List[TransformedBlock]
    compliance_passed: bool = Field(
        default=True, 
        description="Guardrail validation flag: indicates whether the output is entirely based on the original text and uses no condescending tone"
    )

# Request body sent by the frontend
class TransformationRequest(BaseModel):
    url_domain: Optional[str] = Field(None, description="Source domain, used only for contextual inference; strictly prohibited from being stored or associated with an identity")
    blocks: List[dict] = Field(
        description="A list of original text blocks containing block_id and text, for example [{'block_id': 'p-1', 'text': '...'}]"
    )

    # # 单个要点
# class BulletPoint(BaseModel):
#     icon: str = Field(
#         description="最能代表该要点的语义图标标签，如 [INFO], [WARNING], [TIME], [PERSON], [LOCATION], [ACTION], [MONEY]"
#     )
#     text: str = Field(
#         description="简洁、主动语态、单句表达的核心事实，保留原文的所有关键专有名词与数据。"
#     )

# # 单个重构后的内容块（对应网页中的一个段落或小节）
# class TransformedBlock(BaseModel):
#     block_id: str = Field(description="段落或区块的唯一标识符")
#     headline: str = Field(description="该区块的简短核心主题（不超过 6 个词）")
#     bullet_points: List[BulletPoint] = Field(description="分解后的层级化要点列表")
#     key_entities: List[str] = Field(
#         default_factory=list, 
#         description="提取的关键专有名词、术语或数字，避免信息遗漏"
#     )

# # 最终返回给前端的响应
# class TransformationResponse(BaseModel):
#     blocks: List[TransformedBlock]
#     compliance_passed: bool = Field(
#         default=True, 
#         description="护栏校验标识：是否完全基于原文且无居高临下的语气"
#     )

# # 前端发来的请求体
# class TransformationRequest(BaseModel):
#     url_domain: Optional[str] = Field(None, description="来源域名，仅用于上下文推断，严禁记录或关联身份")
#     blocks: List[dict] = Field(
#         description="包含 block_id 和 text 的原文段落列表，例如 [{'block_id': 'p-1', 'text': '...'}]"
#     )