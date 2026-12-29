from app.integrations.mutual_fund_data import (
    download_nav_data,
    parse_nav_data
)

def get_all_mutual_funds():
    raw_data = download_nav_data()
    return parse_nav_data(raw_data)

def search_mutual_funds(
    search_term: str,
    page: int = 1,
    page_size: int = 20
):
    schemes = get_all_mutual_funds()

    search_term = search_term.strip().lower()

    results = [
        scheme
        for scheme in schemes
        if search_term in scheme["scheme_name"].lower()
    ]

    total_results = len(results)

    start = (page - 1) * page_size
    end = start + page_size

    return {
        "total_results": total_results,
        "page": page,
        "page_size": page_size,
        "schemes": results[start:end]
    }