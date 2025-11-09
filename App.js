import React, { useState } from "react";
import UploadForm from "./components/UploadForm";
import ChatPanel from "./components/ChatPanel";

export default function App() {
  const [docId, setDocId] = useState(null);

  return (
    <div style={{ maxWidth: 900, margin: "auto", padding: 20, fontFamily: "Arial" }}>
      <h1>ChatDoc AI — Document Q&A</h1>
      <p>Upload a PDF and ask questions about it.</p>
      <UploadForm onUploaded={(id) => setDocId(id)} />
      <hr />
      <ChatPanel docId={docId} />
    </div>
  );
}
