# backend/retriever/doc_ingestion.py
import os
from pathlib import Path
from langchain.text_splitter import RecursiveCharacterTextSplitter
from PyPDF2 import PdfReader
import pandas as pd
from backend.utils.settings import settings

# Supported file types
SUPPORTED_EXTENSIONS = [".pdf", ".csv"]

def load_documents(data_dir=None):
    """
    Load all PDFs and CSVs from data directory.
    Returns a list of raw text documents.
    """
    data_dir = data_dir or settings.sample_reports_dir
    documents = []

    for file_path in Path(data_dir).rglob("*"):
        if file_path.suffix.lower() == ".pdf":
            documents.append(load_pdf(file_path))
        elif file_path.suffix.lower() == ".csv":
            documents.extend(load_csv(file_path))
    return documents

def load_pdf(file_path):
    reader = PdfReader(str(file_path))
    text = ""
    for page in reader.pages:
        text += page.extract_text() + "\n"
    return text

def load_csv(file_path):
    """
    Convert CSV rows to strings
    """
    df = pd.read_csv(file_path)
    # Optional: remove empty columns
    df = df.dropna(how='all', axis=1)
    rows_text = df.astype(str).apply(lambda x: " | ".join(x), axis=1).tolist()
    return rows_text

def chunk_documents(documents, chunk_size=1000, chunk_overlap=100):
    """
    Split documents into chunks for embeddings
    """
    text_splitter = RecursiveCharacterTextSplitter(
        chunk_size=chunk_size,
        chunk_overlap=chunk_overlap
    )
    chunks = []
    for doc in documents:
        chunks.extend(text_splitter.split_text(doc))
    return chunks

if __name__ == "__main__":
    docs = load_documents()
    print(f"Loaded {len(docs)} documents.")
    chunks = chunk_documents(docs)
    print(f"Created {len(chunks)} text chunks.")
