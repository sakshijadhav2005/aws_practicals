# PharmaMind AI: Production-Grade Architecture & Implementation Guide
### Multi-Agent Biomedical Research Intelligence Platform

---

## 1. Executive Summary & Vision

**PharmaMind AI** is an enterprise-grade Biomedical Research Intelligence platform engineered to transform raw, fragmented biomedical data (scientific literature, clinical trial registries, biomarker databases, and safety alerts) into validated, high-confidence evidence syntheses and comprehensive research intelligence reports.

Unlike naive RAG systems that rely solely on flat vector similarity searches, PharmaMind AI deploys a **Tri-RAG Retrieval Architecture (Hybrid RAG + GraphRAG + Agentic RAG)** governed by **LangGraph Multi-Agent Orchestration**, standardized by the **Model Context Protocol (MCP)**, protected by **Bi-Directional Guardrails**, continuously validated through an **Automated Evaluation Pipeline (Ragas/DeepEval)**, and monitored end-to-end via **Langfuse Observability**.

```
+---------------------------------------------------------------------------------------------------------+
|                                              CLIENT TIER                                                |
|                   React 19 + TypeScript + Vite + Tailwind CSS + Cytoscape Graph UI                     |
+---------------------------------------------------------------------------------------------------------+
                                                     |  (REST / WebSocket / SSE Streams)
                                                     v
+---------------------------------------------------------------------------------------------------------+
|                                              GATEWAY TIER                                               |
|               API Gateway (FastAPI / Traefik / Envoy)  -->  Auth, Rate Limit (Redis Token Bucket)       |
|               Input Guardrails (NeMo / Llama-Guard)    -->  Prompt Injection & Policy Check             |
|               LLM Gateway (LiteLLM Proxy)              -->  Fallback, Load Balancing, Cost Tracking      |
+---------------------------------------------------------------------------------------------------------+
                                                     |
                                                     v
+---------------------------------------------------------------------------------------------------------+
|                                    MULTI-AGENT ORCHESTRATION (LangGraph)                               |
|                                                                                                         |
|                                          [Coordinator Agent]                                            |
|                                           (Deconstruct & Plan)                                          |
|                                                     |                                                   |
|             +-----------------------+---------------+-----------------------+                           |
|             |                       |                                       |                           |
|    [Literature Agent]     [Clinical Trial Agent]                    [Biomarker Agent]                   |
|    (PubMed, BioRxiv)       (ClinicalTrials.gov)                     (UniProt, ChEMBL)                   |
|             |                       |                                       |                           |
|             +-----------------------+---------------+-----------------------+                           |
|                                                     |                                                   |
|                                             [Safety Agent]                                              |
|                                        (FDA FAERS, Adverse Events)                                      |
|                                                     |                                                   |
|                                            [Evidence Agent]                                             |
|                                    (De-duplicate, Cross-Check, Rank)                                    |
|                                                     |                                                   |
|                                             [Report Agent]                                              |
|                                   (Synthesize, TableGen, Citations)                                     |
+---------------------------------------------------------------------------------------------------------+
                         |                                                     |
                         | (Tools via MCP JSON-RPC 2.0)                        | (Retrieval & Knowledge)
                         v                                                     v
+-----------------------------------------------------+ +-------------------------------------------------+
|                    MCP PROTOCOL LAYER               | |              TRI-RAG RETRIEVAL TIER             |
|  - PubMed MCP Server (E-Utilities, Entrez)          | |  1. Hybrid RAG (Dense Vector + BM25 Sparse +    |
|  - ClinicalTrials.gov MCP Server (API v2)           | |     Cross-Encoder Reranking)                    |
|  - PDF Processing MCP Server (MinerU / Marker)      | |  2. GraphRAG (Neo4j Cypher Traversal +          |
|  - PostgreSQL Metadata MCP Server                   | |     Hierarchical Leiden Community Summaries)   |
|                                                     | |  3. Agentic RAG (Self-Correction, Web Search    |
|                                                     | |     Fallbacks, Dynamic Expansion)               |
+-----------------------------------------------------+ +-------------------------------------------------+
                                                                               |
                                                                               v
+---------------------------------------------------------------------------------------------------------+
|                                            STORAGE & PERSISTENCE                                        |
|   PostgreSQL (Metadata / Users / Logs)  |  Neo4j (Biomedical KG)  |  ChromaDB / Qdrant (Vector Store)   |
+---------------------------------------------------------------------------------------------------------+
                                                     |
                                                     v
+---------------------------------------------------------------------------------------------------------+
|                                        OUTPUT GUARDRAILS & EVALUATION                                   |
|   - Hallucination Filter (Cross-check against source chunks)                                            |
|   - Strict Citation Validator (Format & DOI / NCTID / PMID verification)                                |
|   - Continuous Eval Pipeline (Ragas Faithfulness, Context Recall, DeepEval GEval)                       |
|   - Observability & Tracing (Langfuse Span Traces, Token Cost Accounting)                              |
+---------------------------------------------------------------------------------------------------------+
```

---

## 2. High-Level System Architecture Diagram (Mermaid)

```mermaid
flowchart TD
    subgraph Client ["Client (React + TypeScript)"]
        UI[Research Workspace UI]
        KGView[Interactive Knowledge Graph]
        StreamView[Live Agent Execution Timeline]
    end

    subgraph Ingress ["API Gateway & Security"]
        APIGW[FastAPI / Traefik API Gateway]
        RateLimiter[Redis Rate Limiter & Token Bucket]
        InputGuard[Input Guardrails & Sanitizer]
        LLMGW[LLM Gateway: LiteLLM Router]
    end

    subgraph AgentOrchestration ["LangGraph Multi-Agent Runtime"]
        Coord[Coordinator Agent]
        LitAgent[Literature Agent]
        TrialAgent[Clinical Trial Agent]
        BioAgent[Biomarker Agent]
        SafeAgent[Safety Agent]
        EvidAgent[Evidence & Consensus Agent]
        RepAgent[Report Generation Agent]
    end

    subgraph MCPLayer ["Model Context Protocol (MCP) Layer"]
        MCF_Lit[PubMed MCP Server]
        MCF_Trial[ClinicalTrials MCP Server]
        MCF_Doc[PDF / Document Parser MCP]
        MCF_DB[Postgres MCP Server]
    end

    subgraph TriRAG ["Tri-RAG Engine"]
        HybridRAG["Hybrid RAG (BGE-M3 + BM25 + FlashRank Reranker)"]
        GraphRAG["GraphRAG (Neo4j Cypher + Leiden Hierarchical Summaries)"]
        AgenticRAG["Agentic RAG (Self-Query, Corrective RAG, Feedback Loops)"]
    end

    subgraph Persistence ["Persistence Layer"]
        PG[(PostgreSQL Relational DB)]
        GraphDB[(Neo4j Knowledge Graph)]
        VectorDB[(ChromaDB / Qdrant Vector DB)]
        Redis[(Redis Cache & State)]
    end

    subgraph QualityAndObs ["Safety, Evals & Observability"]
        OutGuard[Output Guardrails & Hallucination Guard]
        RagasEval[Ragas & DeepEval Evaluation Suite]
        LangfuseObs[Langfuse Full Trace & Metrics Pipeline]
    end

    UI --> APIGW
    APIGW --> RateLimiter
    RateLimiter --> InputGuard
    InputGuard --> Coord

    Coord --> LitAgent
    Coord --> TrialAgent
    Coord --> BioAgent
    Coord --> SafeAgent

    LitAgent --> MCF_Lit & MCF_Doc
    TrialAgent --> MCF_Trial
    BioAgent --> TriRAG
    SafeAgent --> TriRAG

    MCF_Lit & MCF_Trial & MCF_Doc & MCF_DB --> TriRAG
    TriRAG --> Persistence

    LitAgent & TrialAgent & BioAgent & SafeAgent --> EvidAgent
    EvidAgent --> RepAgent
    RepAgent --> OutGuard
    OutGuard --> RagasEval
    OutGuard --> UI

    Coord & LitAgent & TrialAgent & BioAgent & SafeAgent & EvidAgent & RepAgent -.-> LLMGW
    LLMGW -.-> LangfuseObs
```

---

## 3. Core Architectural Subsystems

### 3.1. API Gateway & LLM Gateway
1. **API Gateway (`server/src/gateway/`)**:
   - Manages JWT authentication, session tokens, and request routing.
   - Redis token-bucket rate-limiting (e.g., 60 requests/minute per researcher).
   - WebSocket and SSE (Server-Sent Events) streaming for real-time agent execution status updates and token-level report rendering.
2. **LLM Gateway (LiteLLM Proxy)**:
   - Dynamic model routing:
     - **Fast / Routine Tasks** (Summarization, Entity Extraction, Classification): `gemini-2.5-flash` / `gpt-4o-mini`
     - **Complex Reasoning / Synthesis** (Coordination, Hypothesis Testing, Evidence Evaluation): `gemini-1.5-pro` / `claude-3-5-sonnet` / `gpt-4o`
   - Automated fallbacks across model providers upon rate limit (`429`) or server errors (`5xx`).
   - Semantic response caching via Redis to eliminate duplicate LLM inference costs on identical scientific queries.

### 3.2. Guardrails Layer
1. **Input Guardrails**:
   - **Prompt Injection & Jailbreak Defense**: Filters adversarial prompt structures targeting biomedical hallucinations or model extraction.
   - **Entity Boundary Enforcement**: Confirms query validity (checks that the query pertains to valid disease targets, genes, pathways, or clinical queries).
2. **Output Guardrails**:
   - **Hallucination Detection**: Cross-references every assertion in generated reports against the retrieved text chunks using token-level NLI (Natural Language Inference).
   - **Strict Citation Validator**: Ensures every biological claim has an associated PubMed PMID, ClinicalTrials NCT ID, or DOI that exists in the database. Claims lacking verifiable citations are flagged or rewritten.
   - **Medical Disclaimer Injector**: Appends regulatory, non-diagnostic AI disclaimers in accordance with HIPAA / FDA guidelines.

### 3.3. Multi-Agent Orchestration (LangGraph StateGraph)
The multi-agent workflow operates as a stateful, directed acyclic graph (DAG) with dynamic looping:

| Agent | Core Function | Inputs | Tool Integrations (MCP / DB) |
| :--- | :--- | :--- | :--- |
| **Coordinator Agent** | Request decomposition, task distribution, state reconciliation | User Goal & Disease Condition | Planner Graph, Router |
| **Literature Agent** | Biomedical papers retrieval, abstract screening, methodology extraction | Disease keywords, Gene symbols | PubMed MCP, BioRxiv API, PDF Parser MCP |
| **Clinical Trial Agent**| Registry parsing, phase identification, primary endpoints & outcomes | Drug candidates, Target IDs | ClinicalTrials.gov MCP |
| **Biomarker Agent** | Molecular target identification, expression levels, pathway mapping | Biological context | UniProt, ChEMBL, Neo4j GraphRAG |
| **Safety Agent** | Adverse reaction cataloging, blackbox warnings, toxicity profile | Drug/Intervention IDs | FDA FAERS, OpenFDA, PubMed Safety |
| **Evidence Agent** | De-duplication, conflicting evidence resolution, confidence scoring (GRADE framework) | Raw findings from all sub-agents | Cross-Encoder Scoring, Consensus Engine |
| **Report Agent** | Executive briefing, structured evidence tables, research gaps, Markdown/PDF synthesis | Validated Evidence Graph & Claims | Citation Engine, Report Compiler |

---

### 3.4. Tri-RAG Retrieval System

```
                         [ USER QUERY ]
                               |
        +----------------------+----------------------+
        |                      |                      |
        v                      v                      v
 [ 1. HYBRID RAG ]      [ 2. GRAPHRAG ]       [ 3. AGENTIC RAG ]
 - Dense: BAAI/bge-m3   - Neo4j Knowledge     - Self-Reflection
   vector similarity      Graph Traversal     - Corrective Query
 - Sparse: BM25/Splade  - Multi-hop Entity       Reformulation
 - Rerank: FlashRank      Linking             - Iterative Search
   Cross-Encoder        - Leiden Communities    if confidence < 0.85
        |                      |                      |
        +----------------------+----------------------+
                               |
                               v
               [ RECIPROCAL RANK FUSION (RRF) ]
                               |
                               v
                 [ TOP-K FILTERED CONTEXT ]
```

1. **Hybrid RAG (`server/src/retrieval/hybrid.py`)**:
   - Combines dense embeddings (`BAAI/bge-m3` or `text-embedding-3-large`) for semantic nuances with sparse BM25 indexing for exact biomedical terminology (e.g., specific variant mutations like *BRAF V600E*).
   - Reciprocal Rank Fusion (RRF) combines scores; a Cross-Encoder reranker selects the top $k$ relevant passages.
2. **GraphRAG (`server/src/retrieval/graph_rag.py`)**:
   - Represents biomedical entities as nodes `(Disease)-[:ASSOCIATED_WITH]->(Biomarker)-[:TARGETED_BY]->(Drug)-[:EVALUATED_IN]->(ClinicalTrial)`.
   - Executes Cypher path traversals to uncover multi-hop relationships invisible to standard vector searches.
   - Utilizes hierarchical Leiden community clustering to generate high-level thematic summaries.
3. **Agentic RAG (`server/src/retrieval/agentic_rag.py`)**:
   - Implements **Self-RAG** and **Corrective RAG (CRAG)**: The agent retrieves, evaluates passage relevance via an LLM judge, and if confidence score is below threshold ($\tau < 0.85$), initiates query reformulation or web fallback search.

---

### 3.5. Model Context Protocol (MCP) Integration
All external tools and data connectors adhere strictly to Anthropic's **Model Context Protocol (MCP)** specification:
- **`mcp-pubmed`**: Exposes endpoints `search_pubmed(query, max_results)`, `fetch_abstract(pmid)`, `extract_mesh_terms(pmid)`.
- **`mcp-clinicaltrials`**: Exposes endpoints `search_trials(condition, intervention, phase)`, `get_trial_details(nct_id)`.
- **`mcp-pdf-parser`**: Exposes endpoints `parse_biomedical_pdf(file_path)`, `extract_tables(file_path)`, `extract_figures(file_path)`.
- **`mcp-postgres`**: Exposes parameterized query tools for structured trial metadata, patient cohort counts, and researcher profiles.

---

### 3.6. Evaluation & Observability Pipeline
1. **Ragas Metrics**:
   - **Faithfulness**: Measures whether all claims in the generated summary can be inferred directly from the context.
   - **Answer Relevance**: Measures whether the synthesized report directly answers the researcher's initial prompt.
   - **Context Recall & Precision**: Evaluates the retrieval tier's ability to pull complete and non-noisy biomedical literature.
2. **DeepEval & Unit Tests for LLMs**:
   - Automated CI/CD evaluation test suite run on every pull request using golden biomedical Q&A benchmarks.
3. **Langfuse Tracing**:
   - Full trace visualization for every agent node, tool call, token breakdown, and latency metric across the entire LangGraph workflow.

---

## 4. Production Repository Structure (Client vs Server Separation)

```
pharmamind-ai/
├── ARCHITECTURE.md                  # Comprehensive System Architecture Blueprint
├── README.md                        # Master Project Documentation & Quickstart
├── docker-compose.yml               # Complete Multi-Container Infrastructure
├── .env.example                     # Environment Variables Template
│
├── client/                          # FRONTEND (React 19 + TypeScript + Vite)
│   ├── package.json
│   ├── tsconfig.json
│   ├── vite.config.ts
│   ├── tailwind.config.js
│   ├── index.html
│   └── src/
│       ├── main.tsx
│       ├── App.tsx
│       ├── api/                     # Typed REST, SSE & WebSocket Clients
│       │   ├── client.ts
│       │   ├── agents.ts
│       │   └── research.ts
│       ├── components/              # UI Components
│       │   ├── layout/              # App Shell, Navbar, Sidebar
│       │   ├── search/              # Query Input, Filters, Disease Selector
│       │   ├── agent-timeline/      # Live Agent Multi-Step Execution Visualizer
│       │   ├── graph-view/          # Interactive Neo4j Cytoscape Graph
│       │   ├── report/              # Executive Report, Evidence Tables, Citations
│       │   └── common/              # Glassmorphism Cards, Badges, Loaders
│       ├── hooks/                   # Custom Hooks (useAgentStream, useKnowledgeGraph)
│       ├── types/                   # Frontend TypeScript Interfaces
│       └── styles/                  # Global CSS & Tailwind Theme
│
├── server/                          # BACKEND (Python 3.11 + FastAPI + LangGraph)
│   ├── pyproject.toml / requirements.txt
│   ├── Dockerfile
│   └── src/
│       ├── main.py                  # FastAPI Application Entrypoint
│       ├── config.py                # Pydantic Settings & Environment
│       │
│       ├── gateway/                 # API & Security Gateway
│       │   ├── router.py            # API Route Definitions
│       │   ├── auth.py              # JWT Authentication & Authorization
│       │   ├── rate_limiter.py      # Redis Token Bucket Rate Limiting
│       │   └── llm_gateway.py       # LiteLLM Proxy & Fallback Router
│       │
│       ├── guardrails/              # Safety & Quality Assurance
│       │   ├── input_guardrails.py  # Prompt Injection & Query Sanitization
│       │   └── output_guardrails.py # Hallucination & Citation Verification
│       │
│       ├── agents/                  # LangGraph Multi-Agent Workflows
│       │   ├── state.py             # Shared LangGraph Agent State Definition
│       │   ├── coordinator.py       # Coordinator / Planner Agent
│       │   ├── literature.py        # Literature Search & Extraction Agent
│       │   ├── clinical_trials.py   # Clinical Trials Intelligence Agent
│       │   ├── biomarker.py         # Biomarker & Target Identification Agent
│       │   ├── safety.py            # Safety, Toxicity & Adverse Event Agent
│       │   ├── evidence.py          # Evidence Scoring & Consensus Agent
│       │   ├── report.py            # Report Generation & Formatting Agent
│       │   └── graph.py             # LangGraph Compiled Workflow StateGraph
│       │
│       ├── mcp/                     # Model Context Protocol (MCP) Servers
│       │   ├── client.py            # MCP Client Pool
│       │   ├── pubmed_server.py     # PubMed MCP Server
│       │   ├── trials_server.py     # ClinicalTrials.gov MCP Server
│       │   ├── pdf_server.py        # PDF Parser MCP Server
│       │   └── postgres_server.py   # Postgres MCP Server
│       │
│       ├── retrieval/               # Tri-RAG Retrieval Engine
│       │   ├── hybrid.py            # Vector + BM25 Hybrid Retrieval + Reranking
│       │   ├── graph_rag.py         # Neo4j GraphRAG & Entity Graph Traversals
│       │   ├── agentic_rag.py       # Self-RAG / Corrective RAG Controller
│       │   └── vector_store.py      # ChromaDB / Qdrant Integration
│       │
│       ├── db/                      # Database Connectors & Models
│       │   ├── postgres.py          # SQLAlchemy Async Session & Models
│       │   ├── neo4j_client.py      # Neo4j Driver & Cypher Query Builders
│       │   └── redis_client.py      # Redis Cache & PubSub
│       │
│       └── evals/                   # Ragas & DeepEval Evaluation Suite
│           ├── ragas_eval.py        # Faithfulness, Recall & Relevance Evaluator
│           └── deepeval_suite.py    # Unit & Integration Tests for LLM outputs
│
└── infra/                           # INFRASTRUCTURE & DEPLOYMENT
    ├── docker/
    │   ├── Dockerfile.client
    │   ├── Dockerfile.server
    │   └── Dockerfile.mcp
    ├── k8s/                         # Kubernetes Deployment & Service Manifests
    └── scripts/                     # Seed Scripts & DB Migrations
        ├── seed_neo4j.py            # Seed Biomedical Knowledge Graph
        └── seed_vector_db.py        # Ingest Initial Paper Corpus
```

---

## 5. End-to-End Implementation Workflow

### Step 1: Database & Storage Tier Setup
- Spin up PostgreSQL for metadata, Neo4j for biomedical graph relations, ChromaDB/Qdrant for vector embeddings, and Redis for state caching.

### Step 2: MCP Layer Implementation
- Implement standard JSON-RPC 2.0 servers for PubMed, ClinicalTrials.gov, and PDF processing.

### Step 3: Tri-RAG Retrieval Engine
- Build dense-sparse hybrid retriever with Cross-Encoder reranking.
- Construct the Neo4j Cypher querying module for GraphRAG multi-hop lookups.
- Implement Corrective RAG (CRAG) decision loops.

### Step 4: Multi-Agent System with LangGraph
- Define the global `ResearchState` containing user goals, raw documents, extracted entities, safety alerts, scored evidence, and final reports.
- Implement nodes for Coordinator, Literature, Clinical Trial, Biomarker, Safety, Evidence, and Report agents.
- Compile the workflow with conditional routing and retry logic.

### Step 5: Guardrails, Gateways & Observability
- Add input sanitization and prompt injection checks.
- Add post-generation citation validation against verified PMIDs/NCTIDs.
- Hook into Langfuse for end-to-end tracing and Ragas for automated scoring.

### Step 6: Full-Featured Frontend
- Build modern React + TypeScript dashboard with live agent workflow visualization, interactive Cytoscape knowledge graph, and downloadable PDF/Markdown report viewer.

---

*This document serves as the architectural standard and reference implementation specification for PharmaMind AI.*
