import uuid
import json
import asyncio
from typing import Dict, Any, List
from fastapi import APIRouter, Depends, HTTPException, Query
from fastapi.responses import StreamingResponse
from pydantic import BaseModel, Field

from src.guardrails.input_guardrails import input_guardrail
from src.agents.graph import research_graph
from src.db.neo4j_client import neo4j_client
from src.db.redis_client import redis_client
from src.gateway.rate_limiter import rate_limiter
from src.gateway.auth import get_current_user

router = APIRouter(prefix="/api", tags=["Research Gateway"])

class ResearchRequest(BaseModel):
    disease: str = Field(..., example="Alzheimer's Disease")
    research_goal: str = Field(..., example="Find validated plasma biomarkers for early preclinical detection.")

class ResearchDispatchResponse(BaseModel):
    session_id: str
    status: str
    disease: str
    research_goal: str

# In-memory execution store for instant retrieval & streaming
active_sessions: Dict[str, Dict[str, Any]] = {}

@router.post("/research/dispatch", response_model=ResearchDispatchResponse)
async def dispatch_research(
    req: ResearchRequest, 
    user: dict = Depends(get_current_user)
):
    # 1. Rate Limiting
    is_allowed, _ = await rate_limiter.check_rate_limit(user.get("sub", "anon"))
    if not is_allowed:
        raise HTTPException(status_code=429, detail="Rate limit exceeded. Please wait a moment.")

    # 2. Input Guardrails
    is_valid, reason = input_guardrail.validate_request(req.disease, req.research_goal)
    if not is_valid:
        raise HTTPException(status_code=400, detail=reason)

    session_id = str(uuid.uuid4())

    initial_state = {
        "session_id": session_id,
        "disease": req.disease,
        "research_goal": req.research_goal,
        "current_agent": "Initializing",
        "step_logs": [],
        "planned_subtasks": [],
        "literature_findings": [],
        "clinical_trials": [],
        "biomarkers": [],
        "safety_signals": [],
        "evidence_items": [],
        "hybrid_context": [],
        "graph_context": "",
        "agentic_confidence": 0.0,
        "report": None,
        "errors": []
    }

    active_sessions[session_id] = {
        "status": "RUNNING",
        "state": initial_state,
        "logs": []
    }

    # Execute workflow in background task
    asyncio.create_task(run_agent_pipeline(session_id, initial_state))

    return ResearchDispatchResponse(
        session_id=session_id,
        status="RUNNING",
        disease=req.disease,
        research_goal=req.research_goal
    )

async def run_agent_pipeline(session_id: str, state: dict):
    try:
        # LangGraph execution
        result = await research_graph.ainvoke(state)
        active_sessions[session_id]["status"] = "COMPLETED"
        active_sessions[session_id]["state"] = result
        active_sessions[session_id]["logs"] = result.get("step_logs", [])
        
        # Publish completion event
        await redis_client.publish_agent_event(session_id, {
            "type": "COMPLETED",
            "session_id": session_id,
            "report": result.get("report")
        })
    except Exception as e:
        active_sessions[session_id]["status"] = "FAILED"
        active_sessions[session_id]["error"] = str(e)
        await redis_client.publish_agent_event(session_id, {
            "type": "ERROR",
            "session_id": session_id,
            "error": str(e)
        })

@router.get("/research/stream/{session_id}")
async def stream_agent_execution(session_id: str):
    """Server-Sent Events (SSE) endpoint to stream real-time agent execution progression."""
    async def event_generator():
        sent_indices = 0
        while True:
            session = active_sessions.get(session_id)
            if not session:
                yield f"data: {json.dumps({'type': 'NOT_FOUND'})}\n\n"
                break

            logs = session.get("logs", [])
            if len(logs) > sent_indices:
                for log in logs[sent_indices:]:
                    yield f"data: {json.dumps({'type': 'STEP_UPDATE', 'step': log})}\n\n"
                sent_indices = len(logs)

            if session.get("status") in ["COMPLETED", "FAILED"]:
                final_data = {
                    "type": session.get("status"),
                    "session_id": session_id,
                    "report": session.get("state", {}).get("report")
                }
                yield f"data: {json.dumps(final_data)}\n\n"
                break

            await asyncio.sleep(0.5)

    return StreamingResponse(event_generator(), media_type="text/event-stream")

@router.get("/research/report/{session_id}")
async def get_report(session_id: str):
    session = active_sessions.get(session_id)
    if not session:
        raise HTTPException(status_code=404, detail="Research session not found")
    
    report = session.get("state", {}).get("report")
    if not report and session.get("status") == "RUNNING":
        return {"status": "RUNNING", "message": "Research pipeline is currently synthesizing findings."}
    
    return {
        "session_id": session_id,
        "status": session.get("status"),
        "report": report,
        "step_logs": session.get("logs", [])
    }

@router.get("/graph/{disease}")
async def get_knowledge_graph(disease: str):
    """Returns nodes and edges for Cytoscape Knowledge Graph visualization."""
    return await neo4j_client.get_disease_subgraph(disease)

@router.get("/health")
async def health_check():
    return {
        "status": "healthy",
        "service": "PharmaMind AI Research Gateway",
        "version": "1.0.0"
    }
