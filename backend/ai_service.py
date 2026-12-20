import os
import json
from dotenv import load_dotenv
from google import genai
from google.genai import types
from prompts import SYSTEM_PROMPT

load_dotenv()

MODEL = os.getenv("GEMINI_MODEL", "gemini-3.8-flash")
_client = None

EMERGENCY_WORDS = [
    "chest pain", "seene mein dard", "seene me dard", "saans", "behosh",
    "bleeding", "khoon", "stroke", "heart attack", "accident",
    "سینے میں درد", "سانس", "بے ہوش", "خون",
]


def get_client():
    """Create the Gemini client only when it is needed."""
    global _client
    if _client is None:
        key = os.getenv("GEMINI_API_KEY")
        if not key:
            raise RuntimeError("GEMINI_API_KEY is not set")
        _client = genai.Client(api_key=key)
    return _client


def fallback_classify(query: str) -> dict:
    """Backup logic: works even if the AI or internet fails."""
    q = query.lower()
    urgent = any(w in q for w in EMERGENCY_WORDS)
    category = "unknown"
    if urgent:
        category = "hospital"
    elif any(w in q for w in ["test", "report", "lab", "ٹیسٹ"]):
        category = "lab"
    elif any(w in q for w in ["dawai", "dawa", "medicine", "pharmacy", "دوا"]):
        category = "pharmacy"
    elif any(w in q for w in ["doctor", "clinic", "ڈاکٹر", "کلینک"]):
        category = "clinic"
    elif "hospital" in q or "ہسپتال" in q:
        category = "hospital"
    return {
        "category": category,
        "explanation": "",
        "urgent": urgent,
        "urgent_message": "Please seek urgent professional care immediately." if urgent else None,
        "keywords": [],
        "language": "unknown",
    }


def classify(query: str) -> dict:
    """Main function. The backend calls this with the user's text."""
    try:
        resp = get_client().models.generate_content(
            model=MODEL,
            contents=query,
            config=types.GenerateContentConfig(
                system_instruction=SYSTEM_PROMPT,
                response_mime_type="application/json",
            ),
        )
        text = resp.text.strip().replace("```json", "").replace("```", "").strip()
        data = json.loads(text)
        if data.get("category") not in ["lab", "clinic", "hospital", "pharmacy", "unknown"]:
            data["category"] = "unknown"
        return data
    except Exception as e:
        print("AI error, using fallback:", e)
        return fallback_classify(query)