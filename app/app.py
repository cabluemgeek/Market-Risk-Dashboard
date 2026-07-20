import sys
import os
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

import streamlit as st
import pandas as pd
import numpy as np
import plotly.graph_objects as go
import plotly.express as px

from src.data_loader import load_prices
from src.portfolio import calculate_returns, create_weights, portfolio_returns, cumulative_returns
from src.risk_metrics import risk_summary, VaR, expected_shortfall, max_drawdown
from src.optimization import efficient_frontier, max_sharpe_portfolio, min_volatility_portfolio
from src.simulation import monte_carlo_simulation, simulation_summary
from src.stress_test import run_all_stress_tests

st.set_page_config(page_title="Institutional Market Risk Dashboard", layout="wide")

# ---- Load data once ----
@st.cache_data
def get_data():
    prices = load_prices("data/prices.csv")
    returns = calculate_returns(prices)
    return prices, returns

prices, returns = get_data()
tickers = list(prices.columns)
weights = create_weights(tickers)
portfolio = portfolio_returns(returns, weights)

st.sidebar.title("Institutional Market Risk Dashboard")
page = st.sidebar.radio(
    "Navigate",
    ["Portfolio Overview", "Performance", "Risk Metrics",
     "Correlation", "VaR Analysis", "Stress Testing", "Monte Carlo"]
)

# ---- Portfolio Overview ----
if page == "Portfolio Overview":
    st.title("Portfolio Overview")
    st.subheader("Asset Prices")
    st.plotly_chart(px.line(prices), use_container_width=True)
    st.subheader("Equal Weights")
    st.dataframe(pd.DataFrame.from_dict(weights, orient="index", columns=["Weight"]))

# ---- Performance ----
elif page == "Performance":
    st.title("Portfolio Performance")
    cum = cumulative_returns(portfolio)
    st.plotly_chart(px.line(cum, title="Cumulative Portfolio Return"), use_container_width=True)

    st.subheader("Efficient Frontier")
    results, _ = efficient_frontier(returns, n_portfolios=2000)
    fig = go.Figure(data=go.Scatter(
        x=results[1], y=results[0], mode="markers",
        marker=dict(color=results[2], colorscale="Viridis", showscale=True)
    ))
    fig.update_layout(xaxis_title="Volatility", yaxis_title="Return")
    st.plotly_chart(fig, use_container_width=True)

    if st.button("Compute Max Sharpe / Min Vol Portfolios"):
        max_sharpe_w = max_sharpe_portfolio(returns)
        min_vol_w = min_volatility_portfolio(returns)
        col1, col2 = st.columns(2)
        col1.write("Max Sharpe Weights")
        col1.dataframe(pd.Series(max_sharpe_w, name="Weight"))
        col2.write("Min Volatility Weights")
        col2.dataframe(pd.Series(min_vol_w, name="Weight"))

# ---- Risk Metrics ----
elif page == "Risk Metrics":
    st.title("Risk Metrics")
    summary = risk_summary(portfolio)
    st.dataframe(pd.Series(summary, name="Value").to_frame())

# ---- Correlation ----
elif page == "Correlation":
    st.title("Correlation Matrix")
    corr = returns.corr()
    fig = px.imshow(corr, color_continuous_scale="RdBu_r", zmin=-1, zmax=1)
    st.plotly_chart(fig, use_container_width=True)

# ---- VaR Analysis ----
elif page == "VaR Analysis":
    st.title("Value at Risk / Expected Shortfall")
    confidence = st.slider("Confidence level", 0.90, 0.99, 0.95, 0.01)
    var = VaR(portfolio, confidence)
    es = expected_shortfall(portfolio, confidence)
    col1, col2 = st.columns(2)
    col1.metric("VaR", f"{var:.2%}")
    col2.metric("Expected Shortfall", f"{es:.2%}")
    st.plotly_chart(px.histogram(portfolio, nbins=100, title="Return Distribution"), use_container_width=True)

# ---- Stress Testing ----
elif page == "Stress Testing":
    st.title("Stress Testing")
    results = run_all_stress_tests(returns, weights)
    st.json(results)

# ---- Monte Carlo ----
elif page == "Monte Carlo":
    st.title("Monte Carlo Simulation")
    n_sims = st.slider("Number of simulations", 1000, 10000, 5000, 1000)
    n_days = st.slider("Horizon (days)", 30, 504, 252, 30)

    if st.button("Run Simulation"):
        sims = monte_carlo_simulation(portfolio, n_simulations=n_sims, n_days=n_days)
        summary = simulation_summary(sims)

        fig = go.Figure()
        for i in range(min(200, sims.shape[1])):
            fig.add_trace(go.Scatter(y=sims[:, i], mode="lines", line=dict(width=0.5), opacity=0.3, showlegend=False))
        st.plotly_chart(fig, use_container_width=True)
        st.dataframe(pd.Series(summary, name="Value").to_frame())