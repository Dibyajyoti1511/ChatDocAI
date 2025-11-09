# backend/chains.py
import os
from typing import List, Optional
from langchain.embeddings import SentenceTransformerEmbeddings
from langchain.vectorstores import FAISS
from langchain.chains import RetrievalQA
from langchain.llms import OpenAI
from langchain import HuggingFacePipeline
from transformers import pipeline, AutoTokenizer, AutoModelForSeq2SeqLM

EMBED_MODEL = os.getenv("EMBED_MODEL", "all-MiniLM-L6-v2")
FALLBACK_GEN_MODEL = os.getenv("FALLBACK_GEN_MODEL", "google/flan-t5-small")

def get_embedding():
    return SentenceTransformerEmbeddings(model_name=EMBED_MODEL)

def build_vectorstore_from_texts(texts: List[str], out_dir: str):
    embeddings = get_embedding()
    vectordb = FAISS.from_texts(texts, embedding=embeddings)
    vectordb.save_local(out_dir)
    return vectordb

def load_vectorstore(out_dir: str):
    embeddings = get_embedding()
    return FAISS.load_local(out_dir, embeddings)

def get_llm_chain(use_openai: bool = False, openai_api_key: Optional[str] = None, local_model_name: Optional[str] = None):
    if use_openai and openai_api_key:
        llm = OpenAI(openai_api_key=openai_api_key, temperature=0.0)
        return llm
    model_name = local_model_name or FALLBACK_GEN_MODEL
    tokenizer = AutoTokenizer.from_pretrained(model_name)
    model = AutoModelForSeq2SeqLM.from_pretrained(model_name)
    device = 0 if os.getenv("CUDA_DEVICE") else -1
    pipe = pipeline("text2text-generation", model=model, tokenizer=tokenizer, device=device)
    hf_llm = HuggingFacePipeline(pipeline=pipe)
    return hf_llm

def build_retrieval_qa(vectordb: FAISS, use_openai: bool = False, openai_api_key: Optional[str] = None, local_model_name: Optional[str] = None):
    llm = get_llm_chain(use_openai=use_openai, openai_api_key=openai_api_key, local_model_name=local_model_name)
    retriever = vectordb.as_retriever(search_type="similarity", search_kwargs={"k": 4})
    qa = RetrievalQA.from_chain_type(llm=llm, chain_type="stuff", retriever=retriever, return_source_documents=True)
    return qa
