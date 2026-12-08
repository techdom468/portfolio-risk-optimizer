"""Portfolio optimisation + Monte Carlo risk (Finance x Data Science)."""
import numpy as np, pandas as pd

def load_prices(tickers, years=3):
    """Live prices via yfinance; falls back to synthetic correlated data if offline."""
    try:
        import yfinance as yf
        df = yf.download(tickers, period=f"{years}y", auto_adjust=True, progress=False)["Close"]
        if df.dropna(how="all").shape[0] > 100:
            return df.dropna(), "live (Yahoo Finance)"
    except Exception:
        pass
    rng = np.random.default_rng(7); n = len(tickers); days = 252 * years
    A = rng.normal(0, .3, (n, n)); cov = (A @ A.T + np.eye(n) * .5) * 3e-4
    r = rng.multivariate_normal(rng.uniform(2e-4, 5e-4, n), cov, days)
    idx = pd.bdate_range(end=pd.Timestamp.today(), periods=days)
    return pd.DataFrame(100 * np.exp(r.cumsum(0)), index=idx, columns=tickers), "synthetic (offline fallback)"

def simulate_portfolios(prices, n=20000, rf=0.06, seed=0):
    """Random-weight Markowitz search -> return, volatility, Sharpe, weights."""
    r = prices.pct_change().dropna(); mu, cov = r.mean() * 252, r.cov() * 252
    w = np.random.default_rng(seed).dirichlet(np.ones(len(mu)), n)
    ret = w @ mu.values; vol = np.sqrt(np.einsum("ij,jk,ik->i", w, cov.values, w))
    return pd.DataFrame({"ret": ret, "vol": vol, "sharpe": (ret - rf) / vol}), w, list(prices.columns)

def monte_carlo_var(prices, weights, capital=1_000_000, days=252, sims=5000, seed=1):
    """Bootstrap-free MC: simulate 1-year portfolio value paths, return VaR/CVaR 95%."""
    r = prices.pct_change().dropna(); mu, cov = r.mean().values, r.cov().values
    sim = np.random.default_rng(seed).multivariate_normal(mu, cov, (sims, days))
    paths = capital * np.cumprod(1 + sim @ np.asarray(weights), axis=1)
    pnl = paths[:, -1] - capital; q = np.percentile(pnl, 5)
    return paths, max(0, -q), max(0, -pnl[pnl <= q].mean())
