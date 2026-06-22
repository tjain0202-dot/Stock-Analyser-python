import requests

API_KEY = "PASTE_YOUR_ALPHA_VANTAGE_API_KEY_HERE"
USD_TO_INR = 83.50


def get_stock_quote(symbol):
    url = "https://www.alphavantage.co/query"
    params = {
        "function": "GLOBAL_QUOTE",
        "symbol": symbol,
        "apikey": API_KEY
    }

    response = requests.get(url, params=params, timeout=10)
    data = response.json()

    if "Global Quote" not in data:
        return None

    quote = data["Global Quote"]

    if "05. price" not in quote or quote["05. price"] == "":
        return None

    price_usd = float(quote["05. price"])
    price_inr = price_usd * USD_TO_INR

    return {
        "symbol": symbol.upper(),
        "price_usd": round(price_usd, 2),
        "price_inr": round(price_inr, 2),
        "currency": "USD"
    }


def get_daily_graph_data(symbol):
    url = "https://www.alphavantage.co/query"
    params = {
        "function": "TIME_SERIES_DAILY",
        "symbol": symbol,
        "outputsize": "compact",
        "apikey": API_KEY
    }

    response = requests.get(url, params=params, timeout=10)
    data = response.json()

    if "Time Series (Daily)" not in data:
        return None

    series = data["Time Series (Daily)"]

    dates = sorted(series.keys())
    prices = []

    for date in dates:
        close_price = float(series[date]["4. close"])
        prices.append(close_price)

    return {
        "dates": dates,
        "prices": prices
    }