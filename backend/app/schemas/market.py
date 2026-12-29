from pydantic import BaseModel
from typing import Optional



class StockRecord(BaseModel):
    date: str
    open: float
    high: float
    low: float
    close: float
    volume: int


class StockHistoryResponse(BaseModel):
    symbol: str
    exchange: str
    records_count: int
    historical_data: list[StockRecord]

class MutualFundScheme(BaseModel):
    scheme_code: str
    isin_growth: str
    isin_reinvestment: str
    scheme_name: str
    plan: str
    option: str
    nav: float
    date: str


class MutualFundSearchResponse(BaseModel):
    query: str
    total_results: int
    page: int
    page_size: int
    schemes: list[MutualFundScheme]