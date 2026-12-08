"""MCP worker that lets Claude Code delegate tasks to an OpenAI model."""
import os
from pathlib import Path

from dotenv import load_dotenv
from mcp.server.fastmcp import FastMCP
from openai import OpenAI

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

mcp = FastMCP("codex-worker")


@mcp.tool()
def ask_codex(prompt: str, system: str = "You are a precise senior software engineer.") -> str:
    """Send a task to the OpenAI model and return its answer."""
    key = os.getenv("OPENAI_API_KEY")
    if not key or key.startswith("your-"):
        return "ERROR: OPENAI_API_KEY is missing in .env"
    client = OpenAI(api_key=key)
    resp = client.chat.completions.create(
        model=os.getenv("OPENAI_MODEL", "gpt-5"),
        messages=[{"role": "system", "content": system},
                  {"role": "user", "content": prompt}],
    )
    return resp.choices[0].message.content


if __name__ == "__main__":
    mcp.run()
