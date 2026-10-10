import uvicorn
from contextlib import asynccontextmanager
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger

from src.config import settings
from src.gateway.router import router as api_router
from src.db.postgres import init_db
from src.db.neo4j_client import neo4j_client
from src.retrieval.hybrid import hybrid_retriever

@asynccontextmanager
async def lifespan(app: FastAPI):
    logger.info("Initializing PharmaMind AI Backend Services...")
    
    # 1. Initialize Relational Database Tables
    try:
        await init_db()
        logger.info("PostgreSQL Database Schema initialized.")
    except Exception as e:
        logger.warning(f"PostgreSQL initialization note: {e}")

    # 2. Seed Biomedical Knowledge Graph in Neo4j
    try:
        await neo4j_client.seed_initial_biomedical_ontology()
        logger.info("Neo4j Knowledge Graph seeded successfully.")
    except Exception as e:
        logger.warning(f"Neo4j connection note: {e}")

    # 3. Seed Hybrid Retriever BM25 corpus
    sample_corpus = [
        {
            "id": "PMID:38271891",
            "content": "Diagnostic Accuracy of Plasma Phosphorylated Tau 217 for Alzheimer Disease. Plasma p-tau217 demonstrated AUC 0.96 for preclinical Alzheimer disease.",
            "metadata": {"type": "paper", "disease": "Alzheimer's Disease"}
        },
        {
            "id": "NCT03887455",
            "content": "Bio-Hermes Study: Biomarker Validation in Preclinical and Early Alzheimer's Disease. Evaluated blood-based p-tau217, Abeta42/40 ratio, NfL.",
            "metadata": {"type": "trial", "disease": "Alzheimer's Disease"}
        },
        {
            "id": "NCT04439071",
            "content": "Clarity AD Phase 3 Study: Lecanemab in Early Alzheimer's Disease. Slowed cognitive decline by 27% with ARIA monitoring protocols.",
            "metadata": {"type": "trial", "disease": "Alzheimer's Disease"}
        }
    ]
    hybrid_retriever.index_documents(sample_corpus)
    logger.info("Hybrid Retrieval BM25 and Vector indices loaded.")

    yield
    
    logger.info("Shutting down PharmaMind AI Backend...")
    await neo4j_client.close()

app = FastAPI(
    title=settings.PROJECT_NAME,
    version=settings.VERSION,
    description="Enterprise Multi-Agent Biomedical Research Intelligence Platform with Tri-RAG, MCP, Guardrails, and Evals.",
    lifespan=lifespan
)

# CORS Configuration
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.CORS_ORIGINS,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Register API Gateway Routes
app.include_router(api_router)

if __name__ == "__main__":
    uvicorn.run("src.main:app", host=settings.HOST, port=settings.PORT, reload=True)
