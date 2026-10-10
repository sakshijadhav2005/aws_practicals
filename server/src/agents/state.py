from typing import List, Dict, Any, Optional
from typing_extensions import TypedDict

class AgentStepLog(TypedDict):
    agent_name: str
    action: str
    status: str
    timestamp: str
    details: Optional[str]

class ResearchState(TypedDict):
    session_id: str
    disease: str
    research_goal: str
    
    # Workflow Execution State
    current_agent: str
    step_logs: List[AgentStepLog]
    
    # Agent Artifacts
    planned_subtasks: List[str]
    literature_findings: List[Dict[str, Any]]
    clinical_trials: List[Dict[str, Any]]
    biomarkers: List[Dict[str, Any]]
    safety_signals: List[Dict[str, Any]]
    evidence_items: List[Dict[str, Any]]
    repurposing_candidates: List[Dict[str, Any]]
    
    # Tri-RAG outputs
    hybrid_context: List[Dict[str, Any]]
    graph_context: str
    agentic_confidence: float
    
    # Final Output
    report: Optional[Dict[str, Any]]
    errors: List[str]
