import numpy as np


def annual_return(returns):
    return returns.mean() * 252


def volatility(returns):
    return returns.std() * np.sqrt(252)


def sharpe_ratio(returns, risk_free=0.03):
    excess = annual_return(returns) - risk_free
    return excess / volatility(returns)


def sortino_ratio(returns, risk_free=0.03):
    downside = returns[returns < 0]
    downside_vol = downside.std() * np.sqrt(252)
    excess = annual_return(returns) - risk_free
    return excess / downside_vol


def max_drawdown(returns):
    cumulative = (1 + returns).cumprod()
    peak = cumulative.cummax()
    drawdown = (cumulative - peak) / peak
    return drawdown.min()


def beta(asset_returns, market_returns):
    cov = np.cov(asset_returns, market_returns)[0][1]
    var = np.var(market_returns)
    return cov / var


def VaR(returns, confidence=0.95):
    return returns.quantile(1 - confidence)


def VaR_parametric(returns, confidence=0.95):
    from scipy.stats import norm
    mu = returns.mean()
    sigma = returns.std()
    z = norm.ppf(1 - confidence)
    return mu + z * sigma


def expected_shortfall(returns, confidence=0.95):
    var = VaR(returns, confidence)
    losses = returns[returns <= var]
    return losses.mean()


def risk_summary(returns, risk_free=0.03):
    return {
        "Annual Return": annual_return(returns),
        "Volatility": volatility(returns),
        "Sharpe Ratio": sharpe_ratio(returns, risk_free),
        "Sortino Ratio": sortino_ratio(returns, risk_free),
        "Max Drawdown": max_drawdown(returns),
        "VaR 95% (historical)": VaR(returns, 0.95),
        "VaR 99% (historical)": VaR(returns, 0.99),
        "Expected Shortfall 95%": expected_shortfall(returns, 0.95),
        "Expected Shortfall 99%": expected_shortfall(returns, 0.99),
    }