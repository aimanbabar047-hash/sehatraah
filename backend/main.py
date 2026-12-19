import json
from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from ai_service import classify

app = FastAPI(title="SehatRaah API")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

DATA_FILE = Path(__file__).resolve().parent.parent / "data" / "facilities.json"


def load_facilities():
    try:
        with open(DATA_FILE, encoding="utf-8") as f:
            return json.load(f)
    except Exception:
        return []


def find_facilities(category, limit=5):
    if category not in ["lab", "clinic", "hospital", "pharmacy"]:
        return []
    items = [x for x in load_facilities() if x.get("type") == category]
    return items[:limit]


class NavigateRequest(BaseModel):
    query: str


@app.get("/")
def health():
    return {"status": "ok", "message": "SehatRaah API running"}


@app.get("/facilities")
def facilities(type: str = None):
    items = load_facilities()
    if type:
        items = [x for x in items if x.get("type") == type]
    return {"status": "ok", "facilities": items}


@app.post("/navigate")
def navigate(req: NavigateRequest):
    query = req.query.strip()
    if not query:
        return {"status": "error", "message": "Please enter your healthcare need."}
    try:
        ai = classify(query)
        found = find_facilities(ai.get("category"))
        return {"status": "ok", "ai": ai, "facilities": found}
    except Exception:
        return {"status": "error", "message": "Something went wrong"}