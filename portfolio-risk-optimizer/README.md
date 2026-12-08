# Portfolio Risk Optimizer (Frontier)
FastAPI backend + vanilla-JS frontend. Markowitz efficient frontier over 20,000 simulated portfolios, Monte Carlo VaR/CVaR, live Yahoo Finance prices (synthetic fallback offline).

## Run locally
```
python -m venv .venv && source .venv/bin/activate   # Windows: .venv\Scripts\activate
pip install -r requirements.txt
uvicorn main:app --reload      # open http://127.0.0.1:8000
```
API docs: http://127.0.0.1:8000/docs  ·  Example: `GET /api/optimize?tickers=TCS.NS,INFY.NS&rf=0.06&capital=1000000`

## Live demo (free)
**Render:** New → Blueprint → pick this repo (uses `render.yaml` + `Dockerfile`).
**Hugging Face Spaces:** New Space → Docker → push this repo (listens on port 7860).
Live URL: `[your-demo-link]`

## AI explanations (optional)
Copy `.env.example` to `.env` and add `GEMINI_API_KEY` and/or `OPENAI_API_KEY`. The "Explain with AI" button then uses them (see `ai.py`). Without keys it still runs and says so. On Render, add the keys as environment variables, never in git.

## Built with Claude Code orchestration
`.claude/`, `servers/`, `.mcp.json` and `CLAUDE.md` come from the multi-platform orchestration setup. Run `claude` here, then try `/stochastic-multi-agent-consensus Review the risk method in core.py for mistakes` to get Claude, GPT and Gemini to cross-check the code.
