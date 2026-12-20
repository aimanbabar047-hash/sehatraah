import { useState } from "react";
import "./App.css";

const API = "http://127.0.0.1:8000";

const EXAMPLES = [
  "mujhe blood test karwana hai",
  "I need a pharmacy",
  "mujhe doctor se milna hai",
];

const TYPE_LABEL = {
  lab: "Laboratory",
  clinic: "Clinic",
  hospital: "Hospital",
  pharmacy: "Pharmacy",
};

function FacilityCard({ f }) {
  return (
    <div className="card">
      <div className="card-top">
        <h3>{f.name}</h3>
        <span className="tag">{TYPE_LABEL[f.type] || f.type}</span>
      </div>
      <p><b>Address:</b> {f.address || "Not available"}</p>
      <p><b>Phone:</b> {f.phone || "Not available"}</p>
      <p><b>Hours:</b> {f.hours || "Not available"}</p>
      <p>
        <b>Services:</b>{" "}
        {f.services && f.services.length ? f.services.join(", ") : "Not available"}
      </p>
      <div className="card-bottom">
        <span className={f.verified ? "badge ok" : "badge warn"}>
          {f.verified ? "Verified" : "Not verified"}
        </span>
        <span className="source">{f.source}</span>
      </div>
    </div>
  );
}

export default function App() {
  const [query, setQuery] = useState("");
  const [loading, setLoading] = useState(false);
  const [error, setError] = useState("");
  const [result, setResult] = useState(null);

  async function search(text) {
    const q = (text ?? query).trim();
    if (!q) {
      setError("Please write your healthcare need first.");
      return;
    }
    setLoading(true);
    setError("");
    setResult(null);
    try {
      const res = await fetch(API + "/navigate", {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        body: JSON.stringify({ query: q }),
      });
      const data = await res.json();
      if (data.status !== "ok") {
        setError(data.message || "Something went wrong.");
      } else {
        setResult(data);
      }
    } catch (e) {
      setError("Could not reach the server. Please check that the backend is running.");
    }
    setLoading(false);
  }

  return (
    <div className="page">
      <header className="header">
        <h1>SehatRaah</h1>
        <p>Find the right type of healthcare facility. Write in Urdu, Roman Urdu or English.</p>
      </header>

      <div className="searchbox">
        <input
          dir="auto"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          onKeyDown={(e) => e.key === "Enter" && search()}
          placeholder="e.g. mujhe blood test karwana hai"
        />
        <button onClick={() => search()} disabled={loading}>
          {loading ? "Searching..." : "Search"}
        </button>
      </div>

      <div className="examples">
        {EXAMPLES.map((ex) => (
          <button
            key={ex}
            className="chip"
            onClick={() => {
              setQuery(ex);
              search(ex);
            }}
          >
            {ex}
          </button>
        ))}
      </div>

      {error && <div className="alert error">{error}</div>}

      {result && (
        <div className="results">
          {result.ai.urgent && (
            <div className="alert urgent">
              <b>Urgent:</b>{" "}
              {result.ai.urgent_message || "Please seek immediate professional care."}
            </div>
          )}

          <div className="summary">
            <span className="tag big">
              {TYPE_LABEL[result.ai.category] || "Not sure"}
            </span>
            <p>{result.ai.explanation || "Here is what we found for you."}</p>
          </div>

          {result.facilities.length === 0 ? (
            <div className="alert info">
              No facilities found for this request yet. Try describing your need in a
              different way.
            </div>
          ) : (
            result.facilities.map((f) => <FacilityCard key={f.id} f={f} />)
          )}
        </div>
      )}

      <footer className="disclaimer">
        SehatRaah is a navigation helper only. It does not diagnose, prescribe or replace a
        healthcare professional. In an emergency, go to the nearest hospital immediately.
      </footer>
    </div>
  );
}