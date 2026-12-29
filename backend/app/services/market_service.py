from datetime import date

from app.integrations.stock_data import get_stock_history


def fetch_stock_history(
    symbol: str,
    exchange: str = "nse",
    start_date: date | None = None,
    end_date: date | None = None
):
    data = get_stock_history(symbol, exchange)

    if data is None:
        raise RuntimeError(
            f"Unable to fetch market data for {symbol}."
        )

    records = []

    for item in data:
        record_date = date.fromisoformat(item["date"])

        if start_date and record_date < start_date:
            continue

        if end_date and record_date > end_date:
            continue

        records.append({
            "date": item["date"],
            "open": item["open"],
            "high": item["high"],
            "low": item["low"],
            "close": item["close"],
            "volume": item["volume"]
        })

    return {
        "symbol": symbol.upper(),
        "exchange": exchange.upper(),
        "records_count": len(records),
        "historical_data": records
    }