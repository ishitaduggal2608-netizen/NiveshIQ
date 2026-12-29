
from fastapi import APIRouter, HTTPException

from app.services.company_service import fetch_company_research
from app.schemas.company import CompanyResearchResponse


router = APIRouter(
    prefix="/api/v1/companies",
    tags=["Company Research"]
)


@router.get(
    "/{symbol}/research",
    response_model=CompanyResearchResponse
)
def get_company_research(symbol: str):
    try:
        return fetch_company_research(symbol.upper())

    except ValueError as error:
        raise HTTPException(
            status_code=404,
            detail=str(error)
        )

    except RuntimeError as error:
        raise HTTPException(
            status_code=502,
            detail=str(error)
        )
