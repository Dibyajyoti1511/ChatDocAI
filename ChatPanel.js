import React, { useState } from "react";
import axios from "axios";

export default function ChatPanel({ docId }) {
  const [question, setQuestion] = useState("");
  const [history, setHistory] = useState([]);
  const [loading, setLoading] = useState(false);

  const ask = async () => {
    if (!docId) return alert("Upload a PDF first.");
    if (!question.trim()) return;
    setLoading(true);
    try {
      const res = await axios.post("http://localhost:8000/query", {
        doc_id: docId,
        question,
        k_retrieval: 4,
      });
      const ans = res.data;
      setHistory([{ q: question, a: ans.answer, sources: ans.sources }, ...history]);
      setQuestion("");
    } catch (err) {
      alert("Error: " + (err.response?.data?.detail || err.message));
    } finally {
      setLoading(false);
    }
  };

  return (
    <div>
      <h3>Ask questions</h3>
      <textarea rows="3" cols="80" value={question} onChange={(e) => setQuestion(e.target.value)} />
      <div>
        <button onClick={ask} disabled={loading} style={{ marginTop: 8 }}>
          {loading ? "Thinking..." : "Ask"}
        </button>
      </div>

      <div style={{ marginTop: 20 }}>
        {history.map((item, idx) => (
          <div key={idx} style={{ border: "1px solid #ddd", padding: 10, marginBottom: 10 }}>
            <b>Q:</b> {item.q}
            <div style={{ marginTop: 8 }}>
              <b>A:</b> {item.a}
            </div>
            <details style={{ marginTop: 8 }}>
              <summary>Sources ({item.sources?.length || 0})</summary>
              <div style={{ whiteSpace: "pre-wrap", marginTop: 6 }}>
                {item.sources?.map((s, i) => (
                  <div key={i}>— {s.slice(0, 500)}{s.length > 500 ? "..." : ""}</div>
                ))}
              </div>
            </details>
          </div>
        ))}
      </div>
    </div>
  );
}
