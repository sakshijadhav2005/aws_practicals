# PharmaMind AI: Multi-Agent Biomedical Research Intelligence Platform

> **A Production-Grade Enterprise AI Architecture** featuring Multi-Agent Orchestration (**LangGraph**), Model Context Protocol (**MCP**), Tri-RAG (**Hybrid RAG + GraphRAG + Agentic RAG**), Biomedical Knowledge Graphs (**Neo4j**), Bi-Directional Guardrails, Automated LLM Evals (**Ragas / DeepEval**), API & LLM Gateways (**LiteLLM**), and End-to-End Observability (**Langfuse**).

---

## 🏗️ System Architecture Overview

```
                                +-------------------------------------------------------+
                                |               REACT 19 + TYPESCRIPT UI                |
                                |     (Interactive Knowledge Graph + Live Timeline)     |
                                +-------------------------------------------------------+
                                                            |
                                                            v
                                +-------------------------------------------------------+
                                |               API & LLM GATEWAY TIER                  |
                                |  FastAPI + Redis Token Bucket + LiteLLM Multi-Router  |
                                +-------------------------------------------------------+
                                                            |
                                                            v
                                +-------------------------------------------------------+
                                |             INPUT GUARDRAILS (NeMo / Safe)            |
                                +-------------------------------------------------------+
                                                            |
                                                            v
                                +-------------------------------------------------------+
                                |         LANGGRAPH MULTI-AGENT ORCHESTRATION           |
                                |                                                       |
                                |                 [Coordinator Agent]                   |
                                |                          |                            |
                                |    +---------------------+---------------------+      |
                                |    |                     |                     |      |
                                | [Literature Agent] [Clinical Trial Agent] [Biomarker] |
                                |    |                     |                     |      |
                                |    +---------------------+---------------------+      |
                                |                          |                            |
                                |                    [Safety Agent]                     |
                                |                          |                            |
                                |                   [Evidence Agent]                    |
                                |                          |                            |
                                |                    [Report Agent]                     |
                                +-------------------------------------------------------+
                                       |                                    |
            (Tool Calls via JSON-RPC)  |                                    | (Tri-RAG Engine)
                                       v                                    v
+-------------------------------------------------------+ +---------------------------------------------+
|                  MCP PROTOCOL LAYER                   | |             TRI-RAG RETRIEVAL TIER          |
|  - PubMed MCP Server (E-Utilities & Abstracts)        | |  1. Hybrid RAG (Dense + BM25 + FlashRank)   |
|  - ClinicalTrials.gov MCP Server (API v2)             | |  2. GraphRAG (Neo4j Multi-Hop Traversal)    |
|  - PDF Processing MCP Server                          | |  3. Agentic RAG (Self-Correction & CRAG)    |
+-------------------------------------------------------+ +---------------------------------------------+
                                                                            |
                                                                            v
                                +-------------------------------------------------------+
                                |               STORAGE & PERSISTENCE TIER              |
                                |   PostgreSQL (Metadata) | Neo4j (KG) | ChromaDB (Vec) |
                                +-------------------------------------------------------+
                                                            |
                                                            v
                                +-------------------------------------------------------+
                                |            OUTPUT GUARDRAILS & EVALUATIONS            |
                                |   Citation Verification + Ragas Faithfulness Score    |
                                +-------------------------------------------------------+
```

---

## 📁 Repository Structure

```
d:/AGENT/briviti/
├── ARCHITECTURE.md                  # Master Comprehensive Architecture & Design Guide
├── README.md                        # Master Project Documentation & Quickstart
├── docker-compose.yml               # Complete Multi-Container Infrastructure
├── .env.example                     # Environment Variables Template
│
├── client/                          # FRONTEND (React 19 + TypeScript + Vite)
│   ├── package.json
│   ├── tsconfig.json
│   ├── vite.config.ts
│   ├── Dockerfile
│   ├── index.html
│   └── src/
│       ├── main.tsx
│       ├── App.tsx
│       ├── api/client.ts            # Typed REST & SSE streaming client
│       ├── types/index.ts           # Shared TypeScript interfaces
│       ├── styles/index.css         # Glassmorphism dark mode design system
│       └── components/
│           ├── layout/Navbar.tsx
│           ├── search/QueryInput.tsx
│           ├── agent-timeline/AgentTimeline.tsx
│           ├── graph-view/KnowledgeGraphView.tsx
│           └── report/ReportViewer.tsx
│
└── server/                          # BACKEND (Python 3.11 + FastAPI + LangGraph)
    ├── requirements.txt
    ├── Dockerfile
    └── src/
        ├── main.py                  # FastAPI Application Entrypoint
        ├── config.py                # Pydantic Settings & Env Management
        ├── gateway/                 # API Gateway, LiteLLM Proxy, Rate Limiter, Auth
        ├── guardrails/              # Input Guardrails & Output Citation Validators
        ├── agents/                  # LangGraph Multi-Agent Workflows (7 Agents)
        ├── mcp/                     # Model Context Protocol (PubMed, Trials, PDF)
        ├── retrieval/               # Tri-RAG (Hybrid, GraphRAG, Agentic RAG)
        ├── db/                      # PostgreSQL, Neo4j, ChromaDB, and Redis
        └── evals/                   # Ragas & DeepEval Evaluation Test Suites
```

---

## 🚀 Quickstart & Setup

### 1. Prerequisites
- **Docker & Docker Compose** (or Node.js 20+ & Python 3.11+)
- OpenAI / Gemini API Key

### 2. Environment Configuration
```bash
cp .env.example .env
# Edit .env and supply your GEMINI_API_KEY or OPENAI_API_KEY
```

### 3. Running with Docker Compose (Recommended)
```bash
docker-compose up --build
```
- **Web App Client**: http://localhost:3000 (or http://localhost:5173 for dev)
- **FastAPI Backend Swagger**: http://localhost:8000/docs
- **Neo4j Graph Browser**: http://localhost:7474 (user: `neo4j`, password: `pharmamind_password`)

### 4. Running Locally in Development Mode

#### Backend:
```bash
cd server
python -m venv venv
# On Windows:
.\venv\Scripts\activate
# On Linux/macOS:
source venv/bin/activate

pip install -r requirements.txt
uvicorn src.main:app --reload --port 8000
```

#### Frontend:
```bash
cd client
npm install
npm run dev
```

---

## 🔬 Core Engineering Highlights

1. **Tri-RAG Engine**:
   - **Hybrid RAG**: Fuses dense semantic vector embeddings (`BAAI/bge-m3`) and BM25 sparse keyword indices with Reciprocal Rank Fusion (RRF).
   - **GraphRAG**: Traverses Neo4j multi-hop paths (`(Disease)->(Biomarker)->(Protein)->(ClinicalTrial)`) and produces hierarchical community summaries.
   - **Agentic RAG**: Implements Self-RAG and Corrective RAG (CRAG) with confidence-based query expansion loops.
2. **Standardized Model Context Protocol (MCP)**:
   - Modular tools for PubMed, ClinicalTrials.gov, and PDF scientific document parsing adhering to MCP JSON-RPC standards.
3. **Bi-Directional Guardrails & Evals**:
   - Input safety filters against prompt injection; Output guardrails ensuring strict citation mapping (PMID/NCTID) and zero hallucination risk ($<0.05$).
4. **Enterprise LLM Gateway**:
   - LiteLLM fallback routing across Gemini, Claude, and GPT with Redis token-bucket rate-limiting.
