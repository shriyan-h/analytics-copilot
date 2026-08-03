from fastapi import FastAPI

from app.api.upload import router as upload_router

app = FastAPI(
    title="Analytics Copilot",
    description="AI-powered Data Analytics Assistant",
    version="1.0.0",
)

app.include_router(upload_router)


@app.get("/")
async def root():
    return {
        "message": "Analytics Copilot API is running 🚀",
        "status": "healthy"
    }
