import numpy as np
import pandas as pd


def calculate_returns(prices):
    return prices.pct_change().dropna()


def create_weights(tickers):
    weight = 1 / len(tickers)
    return {ticker: weight for ticker in tickers}


def portfolio_returns(returns, weights):
    tickers = list(weights.keys())
    w = np.array([weights[t] for t in tickers])
    aligned = returns[tickers]
    return aligned.dot(w)


def cumulative_returns(returns):
    return (1 + returns).cumprod() - 1