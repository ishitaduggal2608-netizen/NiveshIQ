from pydantic import BaseModel
from typing import Optional


class CompanyResearchResponse(BaseModel):
    company_name: Optional[str] = None
    symbol: Optional[str] = None
    isin: Optional[str] = None
    sector: Optional[str] = None
    industry: Optional[str] = None

    market_price: Optional[float] = None
    market_cap: Optional[float] = None
    pe_ratio: Optional[float] = None
    pb_ratio: Optional[float] = None

    latest_revenue: Optional[float] = None
    latest_net_income: Optional[float] = None
    latest_eps: Optional[float] = None

    ebitda_margin: Optional[float] = None
    operating_margin: Optional[float] = None
    net_margin: Optional[float] = None

    latest_financial_period: Optional[str] = None
    market_data_date: Optional[str] = None
    data_source: Optional[str] = None
    stale: Optional[bool] = None