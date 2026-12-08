"""MCP worker that lets Claude Code delegate tasks to a Google Gemini model."""
import os
from pathlib import Path

from dotenv import load_dotenv
from google import genai
from google.genai import types
from mcp.server.fastmcp import FastMCP

load_dotenv(Path(__file__).resolve().parent.parent / ".env")

mcp = FastMCP("gemini-worker")


@mcp.tool()
def ask_gemini(prompt: str, system: str = "You are a precise, creative problem solver.") -> str:
    """Send a task to the Gemini model and return its answer."""
    key = os.getenv("GEMINI_API_KEY")
    if not key or key.startswith("your-"):
        return "ERROR: GEMINI_API_KEY is missing in .env"
    client = genai.Client(api_key=key)
    resp = client.models.generate_content(
        model=os.getenv("GEMINI_MODEL", "gemini-2.5-pro"),
        contents=prompt,
        config=types.GenerateContentConfig(system_instruction=system),
    )
    return resp.text


if __name__ == "__main__":
    mcp.run()
