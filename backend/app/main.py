from fastapi import FastAPI
from app.api.market import router as market_router
from app.api.auth import router as auth_router
from app.api.mutual_funds import router as mutual_funds_router
from app.api.company import router as company_router
from app.api.watchlist import router as watchlist_router

app = FastAPI(
    title="NiveshIQ API",
    description="AI-Powered Investment Intelligence and Financial Cybersecurity Platform",
    version="1.0.0"
)


app.include_router(auth_router)
app.include_router(market_router)
app.include_router(mutual_funds_router)
app.include_router(company_router)
app.include_router(watchlist_router)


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