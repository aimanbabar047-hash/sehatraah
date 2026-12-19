# \# SehatRaah Backend (FastAPI)

# 

# \## Run instructions

# 

# 1\. cd backend

# 2\. py -3 -m venv venv

# 3\. venv\\Scripts\\activate

# 4\. pip install -r requirements.txt

# 5\. pip install fastapi uvicorn

# 6\. Create a file named .env in the backend folder with:

# &#x20;  GEMINI\_API\_KEY=your\_key\_here

# 7\. uvicorn main:app --reload

# 8\. Open http://127.0.0.1:8000/docs to test.

# 

# \## Endpoints

# 

# \- GET  /            Health check

# \- POST /navigate    Body: { "query": "user text" }

# \- GET  /facilities  Optional: ?type=lab

# 

# Facility data is read from data/facilities.json.

# Response format: see docs/API\_FORMAT.md

