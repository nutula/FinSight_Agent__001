# backend/retriever/rag_agent.py
from langchain.chains import RetrievalQA
from langchain.chat_models import ChatOpenAI
from backend.retriever.vector_store import load_vector_store
from backend.utils.settings import settings

def init_rag_agent(vector_store=None):
    """
    Initialize RAG agent with FAISS vector store
    """
    vector_store = vector_store or load_vector_store()
    if not vector_store:
        raise ValueError("Vector store not loaded. Run vector_store.create_vector_store() first.")

    # Initialize LLM
    llm = ChatOpenAI(model="gpt-4o-mini", temperature=0,
                     openai_api_key=settings.openai_api_key)

    # Setup RetrievalQA chain
    qa_chain = RetrievalQA.from_chain_type(
        llm=llm,
        retriever=vector_store.as_retriever(search_type="similarity", search_kwargs={"k": 5}),
        return_source_documents=True
    )

    return qa_chain

if __name__ == "__main__":
    agent = init_rag_agent()
    query = "Summarize JPMorgan’s liquidity risk section."
    result = agent.run(query)
    print("Answer:\n", result)
