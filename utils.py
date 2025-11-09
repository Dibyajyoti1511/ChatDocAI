# backend/utils.py
import os
import pdfplumber
from typing import List
from sentence_transformers import SentenceTransformer
import numpy as np
import faiss
import json
import hashlib

EMBED_MODEL_NAME = os.getenv("EMBED_MODEL", "all-MiniLM-L6-v2")

def extract_text_from_pdf(path: str) -> str:
    text = []
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            ptext = page.extract_text()
            if ptext:
                text.append(ptext)
    return "\n".join(text)

def chunk_text(text: str, chunk_size: int = 500, overlap: int = 50) -> List[str]:
    tokens = text.split()
    chunks = []
    i = 0
    while i < len(tokens):
        chunk = tokens[i:i+chunk_size]
        chunks.append(" ".join(chunk))
        i += chunk_size - overlap
    return chunks

def get_embedding_model():
    model = SentenceTransformer(EMBED_MODEL_NAME)
    return model

def embed_texts(texts: List[str], model=None) -> np.ndarray:
    if model is None:
        model = get_embedding_model()
    embs = model.encode(texts, show_progress_bar=False, convert_to_numpy=True)
    return embs.astype("float32")

def save_faiss_index(index, vectors, meta, out_dir: str):
    os.makedirs(out_dir, exist_ok=True)
    faiss.write_index(index, os.path.join(out_dir, "index.faiss"))
    np.save(os.path.join(out_dir, "vectors.npy"), vectors)
    with open(os.path.join(out_dir, "metadata.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

def load_faiss_index(out_dir: str):
    idx_path = os.path.join(out_dir, "index.faiss")
    meta_path = os.path.join(out_dir, "metadata.json")
    if not os.path.exists(idx_path):
        return None, None
    index = faiss.read_index(idx_path)
    with open(meta_path, "r", encoding="utf-8") as f:
        meta = json.load(f)
    return index, meta

def build_faiss_index(embeddings):
    dim = embeddings.shape[1]
    index = faiss.IndexFlatIP(dim)
    faiss.normalize_L2(embeddings)
    index.add(embeddings)
    return index

def doc_id_from_filename(filename: str) -> str:
    h = hashlib.sha1(filename.encode()).hexdigest()
    return h
