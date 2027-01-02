from fastapi import FastAPI
from app.api.market import router as market_router
from app.api.auth import router as auth_router
from app.api.mutual_funds import router as mutual_funds_router
from app.api.company import router as company_router
from app.api.watchlist import router as watchlist_router
from app.api.portfolio import router as portfolio_router
from app.api.transactions import router as transactions_router
from app.api.holdings import router as holdings_router
from app.api.transaction_history import router as transaction_history_router
from app.api.portfolio_summary import router as portfolio_summary_router
from app.api.security import router as security_router
from app.api.security_history import router as security_history_router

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
app.include_router(portfolio_router)
app.include_router(transactions_router)
app.include_router(holdings_router)
app.include_router(transaction_history_router)
app.include_router(portfolio_summary_router)
app.include_router(security_router)
app.include_router(security_history_router)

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