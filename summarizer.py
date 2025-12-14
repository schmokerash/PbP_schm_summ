from openai import OpenAI
import os
from dotenv import load_dotenv

load_dotenv()  # <-- make sure this is the first thing

client = OpenAI(api_key=os.getenv("OPENAI_API_KEY"))

SYSTEM_PROMPT = """
You are summarizing a play-by-post D&D campaign.
Produce a structured recap with:
- Major events
- Player character actions (grouped by character)
- NPC actions or revelations
- New plot hooks
- Unresolved questions
Be concise, accurate, and do NOT invent events.
"""

def summarize(text: str) -> str:
    response = client.chat.completions.create(
        model="gpt-4o-mini",
        messages=[
            {"role": "system", "content": SYSTEM_PROMPT},
            {"role": "user", "content": text}
        ],
        temperature=0.2
    )
    return response.choices[0].message.content
