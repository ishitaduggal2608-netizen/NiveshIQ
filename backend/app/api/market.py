from fastapi import APIRouter, HTTPException, Query

from app.services.market_service import fetch_stock_history
from app.schemas.market import StockHistoryResponse
from datetime import date

router = APIRouter(
    prefix="/api/v1/market",
    tags=["Market Intelligence"]
)


@router.get(
    "/stocks/{symbol}",
    response_model=StockHistoryResponse
)
def get_stock(
    symbol: str,
    exchange: str = Query(default="nse"),
    start_date: date | None = None,
    end_date: date | None = None
):
    if start_date and end_date and start_date > end_date:
        raise HTTPException(
            status_code=400,
            detail="start_date cannot be after end_date."
        )

    try:
        return fetch_stock_history(
            symbol,
            exchange,
            start_date,
            end_date
        )

    except RuntimeError as error:
        raise HTTPException(
            status_code=502,
            detail=str(error)
        )