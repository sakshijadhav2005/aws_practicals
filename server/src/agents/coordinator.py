import datetime
from typing import Dict, Any
from src.agents.state import ResearchState

async def coordinator_node(state: ResearchState) -> Dict[str, Any]:
    """Coordinator Agent: Deconstructs the research query and formulates targeted sub-agent tasks."""
    disease = state["disease"]
    goal = state["research_goal"]

    subtasks = [
        f"Search peer-reviewed literature for {disease} and {goal}",
        f"Identify active Phase 2/3 clinical trials evaluating candidates for {disease}",
        f"Extract molecular biomarkers and mechanistic targets for {disease}",
        f"Analyze safety profiles, adverse events, and blackbox warnings",
        f"Harmonize evidence confidence using GRADE criteria and synthesize report"
    ]

    log_entry = {
        "agent_name": "Coordinator Agent",
        "action": "Deconstructed query and initialized sub-agent tasks",
        "status": "SUCCESS",
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "details": f"Planned {len(subtasks)} multi-agent discovery tracks."
    }

    return {
        "current_agent": "Coordinator Agent",
        "planned_subtasks": subtasks,
        "step_logs": state.get("step_logs", []) + [log_entry]
    }
