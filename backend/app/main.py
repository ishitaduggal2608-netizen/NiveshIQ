from fastapi import FastAPI

app = FastAPI(
    title="NiveshIQ API",
    description="AI-Powered Investment Intelligence and Financial Cybersecurity Platform",
    version="1.0.0"
)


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