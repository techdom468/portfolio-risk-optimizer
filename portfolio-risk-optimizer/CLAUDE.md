# Portfolio Risk Optimizer (Frontier)
FastAPI app: `core.py` (maths/ML) → `main.py` (API) → `static/index.html` (UI). `ai.py` is optional AI narration.
- Claude is orchestrator and final decision maker; `ask_codex` (OpenAI) and `ask_gemini` are workers in `servers/`.
- Use `/stochastic-multi-agent-consensus <task>` only for hard or high-stakes questions (model validity, finance maths).
- Never print or commit API keys; they live only in `.env`.
- Keep the UI dependency-free (no build step).
