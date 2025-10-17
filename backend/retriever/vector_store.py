# backend/retriever/vector_store.py
import os
from langchain.vectorstores import FAISS
from langchain.embeddings import OpenAIEmbeddings
from backend.retriever.doc_ingestion import load_documents, chunk_documents
from backend.utils.settings import settings

VECTOR_STORE_PATH = settings.vector_db_path

def create_vector_store(documents=None):
    """
    Load documents, chunk, embed, and store in FAISS
    """
    if documents is None:
        documents = load_documents()
    chunks = chunk_documents(documents)

    # Initialize embeddings
    embeddings = OpenAIEmbeddings(model="text-embedding-3-large",
                                  openai_api_key=settings.openai_api_key)

    # Create FAISS vector store
    vector_store = FAISS.from_texts(chunks, embedding=embeddings)

    # Save to disk
    vector_store.save_local(VECTOR_STORE_PATH)
    print(f"✅ Vector store created and saved to {VECTOR_STORE_PATH}")
    return vector_store

def load_vector_store():
    """
    Load vector store from disk
    """
    embeddings = OpenAIEmbeddings(model="text-embedding-3-large",
                                  openai_api_key=settings.openai_api_key)
    if os.path.exists(VECTOR_STORE_PATH):
        vector_store = FAISS.load_local(VECTOR_STORE_PATH, embeddings)
        print(f"✅ Vector store loaded from {VECTOR_STORE_PATH}")
        return vector_store
    else:
        print("⚠️ Vector store not found. Create it first using create_vector_store().")
        return None

if __name__ == "__main__":
    create_vector_store()
