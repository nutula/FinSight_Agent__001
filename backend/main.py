# backend/main.py
from fastapi import FastAPI, Depends
from pydantic import BaseModel
from backend.agents.agent_orchestrator import AgentOrchestrator
from backend.utils.settings import Settings
from backend.utils.auth import verify_token
import opentelemetry
#from opentelemetry import trace
#from opentelemetry.sdk.trace import TracerProvider
#from opentelemetry.sdk.trace.export import BatchSpanProcessor, ConsoleSpanExporter

app = FastAPI(title="finSight-Agent API", version="1.0.0")

# Initialize the orchestrator once at startup
agent = AgentOrchestrator()


trace.set_tracer_provider(TracerProvider())
tracer = trace.get_tracer(__name__)
span_processor = BatchSpanProcessor(ConsoleSpanExporter())
trace.get_tracer_provider().add_span_processor(span_processor)

# -----------------------------
# Request models
# -----------------------------
class RAGQuery(BaseModel):
    question: str

class StockQuery(BaseModel):
    ticker: str

class CombinedQuery(BaseModel):
    question: str
    ticker: str

# -----------------------------
# API Endpoints
# -----------------------------
@app.get("/")
def read_root():
    return {"message": "Welcome to finSight-Agent API 🚀"}

@app.post("/rag_query")
def rag_query(payload: RAGQuery, user=Depends(verify_token)):
    with tracer.start_as_current_span("RAG Query"):
        answer = agent.query_rag(payload.question)
    return {"answer": answer}

@app.post("/stock_price")
def stock_price(payload: StockQuery):
    price = agent.query_stock(payload.ticker)
    return {"ticker": payload.ticker, "price": price}

@app.post("/financial_ratios")
def financial_ratios(payload: StockQuery):
    ratios = agent.query_financial_ratios(payload.ticker)
    return {"ticker": payload.ticker, "ratios": ratios}

@app.post("/combined_query")
def combined_query(payload: CombinedQuery):
    result = agent.combined_query(payload.question, payload.ticker)
    return result






