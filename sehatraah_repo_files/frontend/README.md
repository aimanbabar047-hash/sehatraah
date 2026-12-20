# Frontend (React + Vite)

Web interface for SehatRaah. It calls the backend at `http://127.0.0.1:8000`.

## Run

The backend must be running first (see `../backend/README.md`).

```bash
npm install
npm run dev
```

Open <http://localhost:5173>

## Main file

`src/App.jsx` contains the search box, facility cards, loading and error states, and the urgent warning. To point the app at a different backend, change the `API` constant at the top of that file.
