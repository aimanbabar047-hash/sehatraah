# Streamlit demo

A single-file demo that uses the backend AI logic and the facility dataset directly, so no separate API server is needed.

## Run

From the project root, with the backend virtual environment active and `backend/.env` configured:

```bash
pip install -r demo/requirements.txt
streamlit run demo/app.py
```

Open <http://localhost:8501>

## Suggested demo flow

1. `mujhe blood test karwana hai` shows laboratories
2. `seene mein shadeed dard hai` shows the urgent banner and hospitals
3. `I need a pharmacy` shows pharmacies
