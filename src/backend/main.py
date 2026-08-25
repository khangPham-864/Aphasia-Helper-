from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from api.routes.health import router as health_router
from api.routes.transform import router as transform_router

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

app.include_router(health_router)
app.include_router(transform_router)

if __name__ == "__main__":
    import uvicorn
    # Start the local development server
    uvicorn.run("main:app", host="127.0.0.1", port=8000, reload=True)
