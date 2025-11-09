# backend/app_langchain.py
import os
import json
import shutil
from fastapi import FastAPI, UploadFile, File, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List
from chains import build_vectorstore_from_texts, load_vectorstore, build_retrieval_qa
from utils import extract_text_from_pdf, chunk_text, doc_id_from_filename
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = os.getenv("OPENAI_API_KEY", None)

BASE_DIR = os.path.dirname(__file__)
INDICES_DIR = os.path.join(BASE_DIR, "indices")
os.makedirs(INDICES_DIR, exist_ok=True)

app = FastAPI(title="ChatDocAI (LangChain + FAISS)")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)

class QueryRequest(BaseModel):
    doc_id: str
    question: str
    k_retrieval: int = 4

@app.post("/upload_pdf")
async def upload_pdf(file: UploadFile = File(...)):
    if not file.filename.lower().endswith(".pdf"):
        raise HTTPException(status_code=400, detail="Only PDF files supported.")
    temp_path = os.path.join(BASE_DIR, "temp_upload.pdf")
    with open(temp_path, "wb") as f:
        content = await file.read()
        f.write(content)

    text = extract_text_from_pdf(temp_path)
    if not text.strip():
        os.remove(temp_path)
        raise HTTPException(status_code=400, detail="No text extracted from PDF.")

    chunks = chunk_text(text, chunk_size=400, overlap=50)
    doc_id = doc_id_from_filename(file.filename)
    out_dir = os.path.join(INDICES_DIR, doc_id)

    if os.path.exists(out_dir):
        shutil.rmtree(out_dir)

    vectordb = build_vectorstore_from_texts(chunks, out_dir)
    with open(os.path.join(out_dir, "info.json"), "w", encoding="utf-8") as f:
        json.dump({"filename": file.filename, "n_chunks": len(chunks)}, f)

    os.remove(temp_path)
    return {"doc_id": doc_id, "n_chunks": len(chunks)}

@app.post("/query")
async def query_document(req: QueryRequest):
    out_dir = os.path.join(INDICES_DIR, req.doc_id)
    if not os.path.exists(out_dir):
        raise HTTPException(status_code=404, detail="Document not found. Upload first.")

    vectordb = load_vectorstore(out_dir)
    if vectordb is None:
        raise HTTPException(status_code=500, detail="Vectorstore load failed.")

    use_openai = bool(OPENAI_API_KEY)
    chain = build_retrieval_qa(vectordb, use_openai=use_openai, openai_api_key=OPENAI_API_KEY)

    try:
        res = chain({"query": req.question})
        answer = res.get("result") if isinstance(res, dict) else str(res)
        source_docs = res.get("source_documents", []) if isinstance(res, dict) else []
        sources = []
        for sd in source_docs:
            if hasattr(sd, "page_content"):
                sources.append(sd.page_content)
            elif isinstance(sd, dict) and sd.get("page_content"):
                sources.append(sd.get("page_content"))
            else:
                sources.append(str(sd))
        return {"answer": answer, "generator": "openai" if use_openai else "local", "sources": sources}
    except Exception as e:
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/health")
async def health():
    return {"status": "ok", "openai": bool(OPENAI_API_KEY)}
