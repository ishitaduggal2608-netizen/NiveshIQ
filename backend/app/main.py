from fastapi import FastAPI

from app.api.auth import router as auth_router


app = FastAPI(
    title="NiveshIQ API",
    description="AI-Powered Investment Intelligence and Financial Cybersecurity Platform",
    version="1.0.0"
)


app.include_router(auth_router)


@app.get("/")
def home():
    return {
        "message": "Welcome to NiveshIQ!",
        "status": "Backend is running successfully"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy"
    }