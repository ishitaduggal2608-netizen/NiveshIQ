from tej import Client


def get_stock_client():
    return Client()


def get_stock_history(
    symbol: str,
    exchange: str = "nse"
):
    try:
        client = get_stock_client()
        data = client.ohlcv(symbol, exchange)

        if not data:
            return []

        return data

    except Exception as error:
        print(f"Error fetching {symbol}: {error}")
        return None