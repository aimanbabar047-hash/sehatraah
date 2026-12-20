# SehatRaah 🩺

**An AI healthcare navigator that helps people find the right type of facility, in Urdu, Roman Urdu or English.**

SehatRaah is a navigation helper. You describe what you need ("mujhe blood test karwana hai"), and it tells you whether to look for a **laboratory, clinic, hospital or pharmacy**, then shows matching places with address, phone, hours and map links. It never diagnoses, prescribes or gives treatment advice, and it points urgent cases to emergency care.

> Built for a 2-day hackathon. Current sample data covers **Faisalabad, Pakistan**.

---

## The problem

Many people in Pakistan are unsure where to go for a given health need: a lab for a test, a clinic for a consultation, a hospital for an emergency, or a pharmacy. Information is scattered, and searching in Urdu or Roman Urdu is awkward on most platforms.

## The solution

1. The user types a need in **Urdu, Roman Urdu or English**.
2. An AI step (Google Gemini) classifies it into one facility type with a short explanation.
3. The app lists matching facilities from a curated dataset, with **Call** and **Maps** links.
4. Emergency wording triggers an **urgent warning** and a recommendation to seek immediate care.

## Features

- Multilingual input (Urdu, Roman Urdu, English)
- AI facility-type classification (lab, clinic, hospital, pharmacy, unknown)
- Safety rules: no diagnosis, no prescriptions, no treatment advice
- Urgent-case detection with a warning banner
- Keyword-based fallback if the AI service or internet fails
- Facility cards with address, phone, hours, services, source and verification status
- Two interfaces: a **React** web app and a **Streamlit** demo

## How it works

```mermaid
flowchart LR
    U[User] --> UI[React app / Streamlit demo]
    UI -->|POST /navigate| API[FastAPI backend]
    API --> AI[Gemini classification + safety rules]
    AI -.->|if AI fails| FB[Keyword fallback]
    API --> DB[(data/facilities.json)]
    DB --> API
    API --> UI
```

## Tech stack

| Layer | Technology |
|---|---|
| Frontend | React (Vite) |
| Demo UI | Streamlit |
| Backend | Python, FastAPI, Uvicorn |
| AI | Google Gemini API |
| Data | JSON file (Google Maps sourced, unverified) |

## Project structure

```
sehatraah/
├── backend/    FastAPI app and AI logic (main.py, ai_service.py, prompts.py)
├── frontend/   React (Vite) web app
├── demo/       Streamlit demo (app.py)
├── data/       facilities.json
├── docs/       API format, architecture notes, demo script
└── README.md
```

## Getting started

### Prerequisites

- Python 3.10 or newer
- Node.js 18 or newer (only for the React app)
- A Gemini API key from [Google AI Studio](https://aistudio.google.com)

### 1. Clone

```bash
git clone https://github.com/aimanbabar047-hash/sehatraah.git
cd sehatraah
```

### 2. Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS / Linux
pip install -r requirements.txt
copy .env.example .env         # Windows  (macOS / Linux: cp .env.example .env)
```

Open `backend/.env` and set your key:

```
GEMINI_API_KEY=your_key_here
```

Run the API:

```bash
uvicorn main:app --reload
```

Interactive docs: <http://127.0.0.1:8000/docs>

### 3a. React frontend

In a second terminal (the backend must be running):

```bash
cd frontend
npm install
npm run dev
```

Open <http://localhost:5173>

### 3b. Streamlit demo (single command, no separate backend needed)

From the project root, with the backend virtual environment active:

```bash
pip install -r demo/requirements.txt
streamlit run demo/app.py
```

Open <https://sehatraah-elb9umfujmtmgkwmkazaat.streamlit.app/>

## API

| Method | Endpoint | Description |
|---|---|---|
| GET | `/` | Health check |
| POST | `/navigate` | Classify a request and return matching facilities |
| GET | `/facilities` | List facilities, optional `?type=lab` |

Example request:

```json
{ "query": "mujhe blood test karwana hai" }
```

Example response (shortened):

```json
{
  "status": "ok",
  "ai": {
    "category": "lab",
    "explanation": "Blood test ke liye laboratory jana chahiye.",
    "urgent": false,
    "urgent_message": null,
    "keywords": ["blood test", "lab"],
    "language": "roman_ur"
  },
  "facilities": [ { "name": "...", "type": "lab", "address": "...", "phone": "..." } ]
}
```

Full format: [`docs/API_FORMAT.md`](docs/API_FORMAT.md)

## Data

`data/facilities.json` holds 12 Faisalabad facilities (labs, hospitals, clinics, pharmacies) collected from Google Maps on 20 Dec 2026. Every record includes a `source` and a `verified` flag. All records are currently **unverified**, and unknown details are stored as `null` rather than guessed. See [`data/README.md`](data/README.md) for the schema.

## Safety and limitations

- SehatRaah is **not** a doctor and does not replace a healthcare professional.
- It does not diagnose, prescribe medicines or recommend treatment.
- In an emergency, go to the nearest hospital immediately (in Punjab, Rescue 1122).
- AI classification can be wrong. Treat results as a starting point.
- Facility details come from public listings and may be outdated. Confirm before visiting.
- The dataset is a small sample for one city, not a complete directory.

## Roadmap

- Verify facility data and add last-checked dates
- Cover more cities and areas
- Map view and distance-based ranking
- Voice input for Urdu
- Stronger evaluation set for classification and safety behaviour

## Team

| Role | Name |
|---|---|
| Team Lead, AI and Backend | Aiman Babar|
| Frontend and UI | Muhammad Taqi |
| Backend | Muhammad Abbas |
| Data | Maryam |
| Testing and QA | Eshal |
| Research and Presentation | Nida |

## Contributing

1. Create a branch: `git checkout -b feature/your-change`
2. Commit small, clear changes
3. Push and open a Pull Request into `main`
4. Never commit `.env` files or API keys

## License

Released under the [MIT License](LICENSE).
