from fastapi import APIRouter, Query

from app.services.mutual_fund_service import search_mutual_funds
from app.schemas.market import MutualFundSearchResponse


router = APIRouter(
    prefix="/api/v1/mutual-funds",
    tags=["Mutual Fund Intelligence"]
)


@router.get(
    "/search",
    response_model=MutualFundSearchResponse
)
def search_funds(
    query: str = Query(min_length=2),
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=20, ge=1, le=100)
):
    results = search_mutual_funds(
        query,
        page,
        page_size
    )

    return {
        "query": query,
        **results
    }