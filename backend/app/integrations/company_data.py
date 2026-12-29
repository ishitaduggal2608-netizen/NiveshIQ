import requests
from pydantic_settings import BaseSettings, SettingsConfigDict

class DalalOSSettings(BaseSettings):
    DALALOS_API_KEY: str

    model_config = SettingsConfigDict(
        env_file=".env",
        extra="ignore"
    )

settings = DalalOSSettings()

BASE_URL = "https://mcp.dalalos.in/v1"

def get_company_profile(symbol: str):
    url = f"{BASE_URL}/stocks/{symbol}/profile"

    headers = {
        "Authorization": f"Bearer {settings.DALALOS_API_KEY}",
        "Accept": "application/json"
    }

    response = requests.get(
        url,
        headers=headers,
        timeout=30
    )

    response.raise_for_status()

    return response.json()

def format_company_profile(data: dict):
    company_data = data.get("data", {})

    identity = company_data.get("identity", {})
    market = company_data.get("market", {})
    fundamentals = company_data.get("fundamentals", {})

    latest_income = fundamentals.get("latest_period_income", {})
    margins = fundamentals.get("latest_period_margins", {})

    return {
        "company_name": identity.get("name"),
        "symbol": identity.get("nse_symbol"),
        "isin": identity.get("isin"),
        "sector": identity.get("sector"),
        "industry": identity.get("industry"),

        "market_price": market.get("price"),
        "market_cap": market.get("market_cap"),
        "pe_ratio": market.get("pe"),
        "pb_ratio": market.get("pb"),

        "latest_revenue": latest_income.get("revenue"),
        "latest_net_income": latest_income.get("net_income"),
        "latest_eps": latest_income.get("eps"),

        "ebitda_margin": margins.get("ebitda_margin"),
        "operating_margin": margins.get("operating_margin"),
        "net_margin": margins.get("net_margin"),

        "latest_financial_period": fundamentals.get("latest_period_end"),
        "market_data_date": market.get("trade_date"),
        "data_source": market.get("source"),
        "stale": data.get("stale")
    }