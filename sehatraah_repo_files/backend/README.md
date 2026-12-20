# Backend (FastAPI + Gemini)

API that classifies a user's healthcare need and returns matching facilities.

## Files

| File | Purpose |
|---|---|
| `main.py` | FastAPI app and endpoints |
| `ai_service.py` | `classify(query)` using Gemini, plus keyword fallback |
| `prompts.py` | System prompt and safety rules |
| `test_ai.py` | Quick manual test of the AI logic |

## Run

```bash
python -m venv venv
venv\Scripts\activate          # Windows
pip install -r requirements.txt
copy .env.example .env         # then add your GEMINI_API_KEY
uvicorn main:app --reload
```

Docs: <http://127.0.0.1:8000/docs>

## Endpoints

- `GET /` health check
- `POST /navigate` body: `{ "query": "user text" }`
- `GET /facilities` optional `?type=lab`

Facilities are read from `../data/facilities.json`. Response format: [`../docs/API_FORMAT.md`](../docs/API_FORMAT.md)

## Safety

The system prompt forbids diagnosis, prescriptions and treatment advice, and marks emergency wording as urgent. If the AI call fails, `fallback_classify()` uses keyword rules so the app keeps working.
