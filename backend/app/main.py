from backend.app.api.datasets import router as dataset_router
from fastapi import FastAPI

app = FastAPI(
    title="InsightFlow AI",
    description="AI-powered Business Intelligence Platform",
    version="1.0.0"
)
app.include_router(dataset_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to InsightFlow AI!",
        "status": "Backend is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "InsightFlow AI"
    }
