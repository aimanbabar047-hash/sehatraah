# Architecture

## Request flow

1. The user enters text in the React app or the Streamlit demo.
2. The app sends `POST /navigate` with `{ "query": "..." }` (Streamlit calls the same functions directly).
3. The backend calls `classify(query)`:
   - Gemini returns a category, a short explanation, an urgent flag, keywords and the language.
   - If the call fails, `fallback_classify()` applies keyword rules, including emergency words.
4. The backend filters `data/facilities.json` by the category.
5. The app shows the category, an urgent banner if needed, and facility cards.

## Components

| Component | Responsibility |
|---|---|
| `backend/main.py` | HTTP endpoints, CORS, facility lookup |
| `backend/ai_service.py` | AI classification, output validation, fallback |
| `backend/prompts.py` | System prompt with safety rules |
| `frontend/src/App.jsx` | React interface |
| `demo/app.py` | Streamlit interface |
| `data/facilities.json` | Facility dataset |

## Design decisions

- **Navigation only.** The AI picks a facility type and never gives medical advice.
- **Structured output.** The model must reply in a fixed JSON shape, and the category is validated against an allowed list.
- **Resilience.** A keyword fallback keeps the app and emergency warnings working without the AI service.
- **Honest data.** Unknown details are `null`, every record has a `source`, and unverified records are labelled.
