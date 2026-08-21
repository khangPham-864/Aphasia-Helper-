import os
import json
import logging
from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException, status
from fastapi.middleware.cors import CORSMiddleware
from openai import AsyncOpenAI

from schemas import TransformationRequest, TransformationResponse
from prompts import SYSTEM_PROMPT, USER_PROMPT_TEMPLATE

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


@app.post(
    "/api/v1/transform",
    response_model=TransformationResponse,
    tags=["Translation"],
    status_code=status.HTTP_200_OK
)
async def transform_web_content(payload: TransformationRequest):
    """
    Receives cleaned webpage text and returns aphasia-friendly UI data
    through strict prompting and structured output constraints.
    This endpoint is completely stateless and does not record any IP addresses,
    browsing history, or contextual logs.
    """
    if not payload.blocks:
        raise HTTPException(status_code=400, detail="No blocks provided for transformation.")

    formatted_input = json.dumps(payload.blocks, ensure_ascii=False)
    user_prompt = USER_PROMPT_TEMPLATE.format(input_text=formatted_input)

    try:
        # Use OpenAI Structured Outputs (Beta Parse) to enforce the Pydantic schema
        completion = await client.beta.chat.completions.parse(
            model="gpt-4o-mini",  # Balances low latency (~1s) with strong instruction-following capabilities
            temperature=0.1,      # Low randomness to minimize hallucinations
            messages=[
                {"role": "system", "content": SYSTEM_PROMPT},
                {"role": "user", "content": user_prompt}
            ],
            response_format=TransformationResponse,
        )

        parsed_response = completion.choices[0].message.parsed

        if not parsed_response:
            raise HTTPException(
                status_code=502, 
                detail="Model response violated schema guardrails."
            )

        return parsed_response

    except HTTPException:
        raise

    except Exception as e:
        # Do not log the original text in case of an exception; only return a safe error
        logger.exception(
            "LLM/API error: %s: %s",
            type(e).__name__,
            str(e)
        )

        raise HTTPException(
            status_code=500, 
            detail="An error occurred while reshaping the text."
        )


if __name__ == "__main__":
    import uvicorn
    # Start the local development server
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)


# # 加载环境变量
# load_dotenv()

# OPENAI_API_KEY = os.getenv("OPENAI_API_KEY")
# if not OPENAI_API_KEY:
#     raise RuntimeError("OPENAI_API_KEY is not set in environment variables.")

# # 初始化异步 OpenAI 客户端
# client = AsyncOpenAI(api_key=OPENAI_API_KEY)

# app = FastAPI(
#     title="Aphasia Web Translation Gateway",
#     description="Stateless, Privacy-by-Design AI Gateway for real-time web UI transformation.",
#     version="1.0.0"
# )

# # -------------------------------------------------------------
# # 隐私与跨域配置 (Privacy-by-Design & CORS)
# # -------------------------------------------------------------
# # 允许来自浏览器插件的调用
# app.add_middleware(
#     CORSMiddleware,
#     allow_origins=["*"],  # 插件环境中通常需要通配，或指定 chrome-extension://<EXTENSION_ID>
#     allow_credentials=False,  # 禁用凭证传递，确保无状态
#     allow_methods=["POST", "OPTIONS"],
#     allow_headers=["Content-Type"],
# )

# @app.get("/health", tags=["System"])
# async def health_check():
#     """轻量健康检查，不读取任何数据。"""
#     return {"status": "ok", "mode": "stateless"}


# @app.post(
#     "/api/v1/transform",
#     response_model=TransformationResponse,
#     tags=["Translation"],
#     status_code=status.HTTP_200_OK
# )
# async def transform_web_content(payload: TransformationRequest):
#     """
#     接收网页清洗后的文本，经由严格的提示词与结构化约束，返回失语症友好的 UI 数据结构。
#     本接口完全无状态，不记录任何 IP、浏览轨迹或上下文日志。
#     """
#     if not payload.blocks:
#         raise HTTPException(status_code=400, detail="No blocks provided for transformation.")

#     formatted_input = json.dumps(payload.blocks, ensure_ascii=False)
#     user_prompt = USER_PROMPT_TEMPLATE.format(input_text=formatted_input)

#     try:
#         # 使用 OpenAI 的 Structured Outputs (Beta Parse) 强制校验 Pydantic 结构
#         completion = await client.beta.chat.completions.parse(
#             model="gpt-4o-mini",  # 兼顾延迟（~1s内）与强大的指令遵循能力
#             temperature=0.1,      # 低随机性，最大程度减少幻觉
#             messages=[
#                 {"role": "system", "content": SYSTEM_PROMPT},
#                 {"role": "user", "content": user_prompt}
#             ],
#             response_format=TransformationResponse,
#         )

#         parsed_response = completion.choices[0].message.parsed

#         if not parsed_response:
#             raise HTTPException(
#                 status_code=502, 
#                 detail="Model response violated schema guardrails."
#             )

#         return parsed_response

#     except Exception as e:
#         # 异常时不打印包含原文的日志，仅向上抛出安全错误
#         raise HTTPException(
#             status_code=500, 
#             detail="An error occurred while reshaping the text."
#         )


# if __name__ == "__main__":
#     import uvicorn
#     # 本地开发启动
#     uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)