# backend/agents/agent_orchestrator.py
from backend.retriever.rag_agent import init_rag_agent
from .tools import fetch_stock_price, fetch_financial_ratios
from backend.utils.settings import settings
import logging

logger = logging.getLogger(settings.APP_NAME)

class AgentOrchestrator:
    """
    Modular agent that:
    - Uses RAG to answer questions from internal docs
    - Fetches live stock/financial data via APIs
    - Performs programmatic operations
    """
    def __init__(self):
        logger.info("Initializing AgentOrchestrator...")
        self.rag_agent = init_rag_agent()

    def query_rag(self, question: str):
        """
        Query internal documents via RAG
        """
        logger.info(f"Querying RAG: {question}")
        result = self.rag_agent.run(question)
        return result

    def query_stock(self, ticker: str):
        """
        Fetch latest stock price
        """
        price = fetch_stock_price(ticker)
        logger.info(f"Stock price for {ticker}: {price}")
        return price

    def query_financial_ratios(self, symbol: str):
        """
        Fetch financial ratios from API
        """
        ratios = fetch_financial_ratios(symbol)
        if ratios:
            logger.info(f"Financial ratios for {symbol} fetched successfully.")
        else:
            logger.warning(f"Failed to fetch financial ratios for {symbol}")
        return ratios

    def combined_query(self, question: str, ticker: str):
        """
        Example of multi-step orchestration:
        1. Answer RAG question
        2. Fetch stock price
        3. Fetch financial ratios
        """
        rag_answer = self.query_rag(question)
        stock_price = self.query_stock(ticker)
        ratios = self.query_financial_ratios(ticker)

        return {
            "rag_answer": rag_answer,
            "stock_price": stock_price,
            "financial_ratios": ratios
        }

if __name__ == "__main__":
    agent = AgentOrchestrator()
    result = agent.combined_query(
        "Summarize JPMorgan’s liquidity risk section.",
        "JPM"
    )
    print(result)
