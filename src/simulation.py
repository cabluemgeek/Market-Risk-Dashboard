import numpy as np
import pandas as pd


def monte_carlo_simulation(
    returns,
    n_simulations=10000,
    n_days=252,
    initial_value=1.0
):
    mu = returns.mean()
    sigma = returns.std()

    simulations = np.zeros((n_days, n_simulations))

    for sim in range(n_simulations):
        daily_returns = np.random.normal(mu, sigma, n_days)
        price_path = initial_value * (1 + daily_returns).cumprod()
        simulations[:, sim] = price_path

    return simulations


def monte_carlo_var(returns, n_simulations=10000, n_days=1, confidence=0.95):
    mu = returns.mean()
    sigma = returns.std()

    simulated_returns = np.random.normal(mu, sigma, n_simulations)
    var = np.percentile(simulated_returns, (1 - confidence) * 100)
    return var


def simulation_summary(simulations):
    final_values = simulations[-1, :]
    return {
        "mean_final_value": np.mean(final_values),
        "median_final_value": np.median(final_values),
        "5th_percentile": np.percentile(final_values, 5),
        "95th_percentile": np.percentile(final_values, 95),
        "worst_case": np.min(final_values),
        "best_case": np.max(final_values),
    }