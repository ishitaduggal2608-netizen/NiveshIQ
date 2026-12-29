import requests

from app.integrations.company_data import (
    get_company_profile,
    format_company_profile
)


def fetch_company_research(symbol: str):
    try:
        data = get_company_profile(symbol)

    except requests.HTTPError as error:
        response = error.response

        if response is not None and response.status_code == 404:
            raise ValueError(
                f"No company found for symbol: {symbol}"
            )

        raise RuntimeError(
            "Company data provider returned an error."
        )

    except requests.RequestException:
        raise RuntimeError(
            "Unable to connect to company data provider."
        )

    if not data or data.get("status") != "success":
        raise ValueError(
            f"No company found for symbol: {symbol}"
        )

    profile = format_company_profile(data)

    if not profile.get("company_name"):
        raise ValueError(
            f"No company profile found for symbol: {symbol}"
        )

    return profile