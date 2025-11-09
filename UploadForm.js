import React, { useState } from "react";
import axios from "axios";

export default function UploadForm({ onUploaded }) {
  const [file, setFile] = useState(null);
  const [status, setStatus] = useState("");

  const upload = async () => {
    if (!file) return alert("Select a PDF");
    setStatus("Uploading...");
    const f = new FormData();
    f.append("file", file);
    try {
      const res = await axios.post("http://localhost:8000/upload_pdf", f, {
        headers: { "Content-Type": "multipart/form-data" },
      });
      setStatus(`Uploaded. doc_id: ${res.data.doc_id}`);
      onUploaded(res.data.doc_id);
    } catch (err) {
      setStatus("Error: " + (err.response?.data?.detail || err.message));
    }
  };

  return (
    <div>
      <input type="file" accept="application/pdf" onChange={(e) => setFile(e.target.files[0])} />
      <button onClick={upload} style={{ marginLeft: 8 }}>
        Upload PDF
      </button>
      <div style={{ marginTop: 8 }}>{status}</div>
    </div>
  );
}
