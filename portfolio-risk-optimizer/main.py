import numpy as np
from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from ai import narrate
from core import load_prices, monte_carlo_var, simulate_portfolios

app = FastAPI(title="Portfolio Risk Optimizer")

@app.get("/api/optimize")
def optimize(tickers: str = "RELIANCE.NS,TCS.NS,HDFCBANK.NS,INFY.NS,GOLDBEES.NS", rf: float = 0.06, capital: float = 1_000_000):
    tk = list(dict.fromkeys(t.strip().upper() for t in tickers.split(",") if t.strip()))[:8]
    if len(tk) < 2:
        raise HTTPException(400, "Enter at least two tickers, separated by commas.")
    prices, src = load_prices(tk)
    if prices.shape[1] < 2:
        raise HTTPException(400, "Fewer than two tickers returned data. Check the symbols (Indian stocks end in .NS).")
    df, W, cols = simulate_portfolios(prices, rf=rf)
    out = {"source": src, "tickers": cols, "capital": capital, "portfolios": {},
           "frontier": df.sample(min(700, len(df)), random_state=0).round(4).to_dict("list")}
    for name, i in (("max_sharpe", df.sharpe.idxmax()), ("min_vol", df.vol.idxmin())):
        paths, var, cvar = monte_carlo_var(prices, W[i], capital)
        out["portfolios"][name] = {"ret": float(df.ret[i]), "vol": float(df.vol[i]), "sharpe": float(df.sharpe[i]),
                                   "weights": dict(zip(cols, W[i].round(4).tolist())), "var": float(var), "cvar": float(cvar),
                                   "fan": np.percentile(paths, [5, 50, 95], axis=0)[:, ::5].round(0).tolist()}
    return out

class Q(BaseModel):
    summary: str = Field(max_length=1500)

@app.post("/api/insight")
def insight(q: Q):
    return narrate("In 3 plain sentences for a retail investor (no advice), explain this portfolio result: " + q.summary)

@app.get("/")
def home():
    return FileResponse("static/index.html")

app.mount("/static", StaticFiles(directory="static"), name="static")
