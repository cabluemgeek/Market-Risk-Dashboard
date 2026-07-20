import pandas as pd
import numpy as np


# Historical crisis windows to replay against your actual return series
CRISIS_PERIODS = {
    "2008 Financial Crisis": ("2008-09-01", "2009-03-01"),
    "COVID Crash": ("2020-02-15", "2020-04-15"),
}

# Shock scenarios applied as instantaneous return shifts
SHOCK_SCENARIOS = {
    "Interest Rate Shock (+200bps)": {
        "TLT": -0.15, "IEF": -0.08, "LQD": -0.06, "HYG": -0.04,
        "default": -0.02
    },
    "Inflation Shock": {
        "GLD": 0.10, "SLV": 0.08, "USO": 0.15, "CPER": 0.10,
        "TLT": -0.10, "IEF": -0.06,
        "default": -0.03
    },
    "Equity Crash (-20%)": {
        "default": -0.20
    },
    "Crypto Collapse (-50%)": {
        "BTC-USD": -0.50, "ETH-USD": -0.50,
        "default": 0.0
    },
}


def historical_scenario(returns, weights, period_name):
    start, end = CRISIS_PERIODS[period_name]
    window = returns.loc[start:end]

    tickers = list(weights.keys())
    w = np.array([weights[t] for t in tickers])
    portfolio_window = window[tickers].dot(w)

    cumulative_loss = (1 + portfolio_window).prod() - 1
    return {
        "period": period_name,
        "start": start,
        "end": end,
        "cumulative_return": cumulative_loss,
        "worst_day": portfolio_window.min(),
    }


def apply_shock(weights, scenario_name):
    shocks = SHOCK_SCENARIOS[scenario_name]
    total_impact = 0
    for ticker, weight in weights.items():
        shock = shocks.get(ticker, shocks.get("default", 0))
        total_impact += weight * shock
    return total_impact


def run_all_stress_tests(returns, weights):
    results = {}

    for period in CRISIS_PERIODS:
        try:
            results[period] = historical_scenario(returns, weights, period)
        except Exception as e:
            results[period] = {"error": str(e)}

    for scenario in SHOCK_SCENARIOS:
        results[scenario] = {"portfolio_impact": apply_shock(weights, scenario)}

    return results