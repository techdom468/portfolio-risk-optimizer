"""Optional AI explanations, reusing the orchestration workers' keys (.env). Works offline without keys."""
import os
from pathlib import Path
from dotenv import load_dotenv
load_dotenv(Path(__file__).parent / ".env")

def narrate(prompt: str) -> dict:
    g, o = os.getenv("GEMINI_API_KEY"), os.getenv("OPENAI_API_KEY")
    try:
        if g and not g.startswith("your-"):
            from google import genai
            r = genai.Client(api_key=g).models.generate_content(model=os.getenv("GEMINI_MODEL", "gemini-2.5-pro"), contents=prompt)
            return {"engine": "gemini", "text": r.text}
        if o and not o.startswith("your-"):
            from openai import OpenAI
            r = OpenAI(api_key=o).chat.completions.create(model=os.getenv("OPENAI_MODEL", "gpt-5"), messages=[{"role": "user", "content": prompt}])
            return {"engine": "openai", "text": r.choices[0].message.content}
    except Exception as e:
        return {"engine": "error", "text": f"AI call failed ({type(e).__name__}). Check your key in .env."}
    return {"engine": "offline", "text": "Add GEMINI_API_KEY or OPENAI_API_KEY to .env to switch on AI explanations."}
