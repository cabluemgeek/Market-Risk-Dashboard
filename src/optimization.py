import numpy as np
from scipy.optimize import minimize


def portfolio_perf(weights, mean_returns, cov_matrix):
    ret = np.dot(weights, mean_returns) * 252
    vol = np.sqrt(np.dot(weights.T, np.dot(cov_matrix, weights))) * np.sqrt(252)
    return ret, vol


def negative_sharpe(weights, mean_returns, cov_matrix, risk_free=0.03):
    ret, vol = portfolio_perf(weights, mean_returns, cov_matrix)
    return -(ret - risk_free) / vol


def portfolio_volatility(weights, mean_returns, cov_matrix):
    return portfolio_perf(weights, mean_returns, cov_matrix)[1]


def max_sharpe_portfolio(returns, risk_free=0.03):
    mean_returns = returns.mean()
    cov_matrix = returns.cov()
    n = len(mean_returns)

    args = (mean_returns, cov_matrix, risk_free)
    constraints = ({"type": "eq", "fun": lambda w: np.sum(w) - 1})
    bounds = tuple((0, 1) for _ in range(n))
    init_guess = np.array([1 / n] * n)

    result = minimize(
        negative_sharpe, init_guess, args=args,
        method="SLSQP", bounds=bounds, constraints=constraints
    )
    return dict(zip(mean_returns.index, result.x))


def min_volatility_portfolio(returns):
    mean_returns = returns.mean()
    cov_matrix = returns.cov()
    n = len(mean_returns)

    args = (mean_returns, cov_matrix)
    constraints = ({"type": "eq", "fun": lambda w: np.sum(w) - 1})
    bounds = tuple((0, 1) for _ in range(n))
    init_guess = np.array([1 / n] * n)

    result = minimize(
        portfolio_volatility, init_guess, args=args,
        method="SLSQP", bounds=bounds, constraints=constraints
    )
    return dict(zip(mean_returns.index, result.x))


def efficient_frontier(returns, n_portfolios=5000):
    mean_returns = returns.mean()
    cov_matrix = returns.cov()
    n = len(mean_returns)

    results = np.zeros((3, n_portfolios))
    weights_record = []

    for i in range(n_portfolios):
        w = np.random.random(n)
        w /= np.sum(w)
        weights_record.append(w)

        ret, vol = portfolio_perf(w, mean_returns, cov_matrix)
        results[0, i] = ret
        results[1, i] = vol
        results[2, i] = (ret - 0.03) / vol  # Sharpe

    return results, weights_record