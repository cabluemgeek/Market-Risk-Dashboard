import yfinance as yf
import pandas as pd
import os


def download_prices(tickers, start, end):
    data = yf.download(
        tickers,
        start=start,
        end=end,
        auto_adjust=True,
        group_by="ticker",
        threads=True
    )

    # yfinance returns a MultiIndex when multiple tickers are passed
    if isinstance(data.columns, pd.MultiIndex):
        prices = pd.concat(
            {t: data[t]["Close"] for t in tickers if t in data.columns.levels[0]},
            axis=1
        )
    else:
        prices = data[["Close"]]
        prices.columns = tickers

    return prices


def save_prices(prices, path="data/prices.csv"):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    prices.to_csv(path)


def load_prices(path="data/prices.csv"):
    prices = pd.read_csv(path, index_col=0, parse_dates=True)
    prices = prices.ffill().dropna(how="all")
    return prices


if __name__ == "__main__":
    tickers = [
        # Stocks
        "AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "TSLA", "JPM", "V", "LLY",
        # Europe
        "MC.PA", "TTE.PA", "BNP.PA", "AIR.PA", "SAP.DE",
        # ETFs
        "SPY", "QQQ", "URTH", "EEM", "VGK",
        # Bonds
        "TLT", "IEF", "LQD", "HYG",
        # Commodities
        "GLD", "SLV", "USO", "CPER",
        # Real estate
        "VNQ",
        # Crypto
        "BTC-USD", "ETH-USD"
    ]

    prices = download_prices(tickers, "2018-01-01", "2026-01-01")
    save_prices(prices)
    print(prices.tail())