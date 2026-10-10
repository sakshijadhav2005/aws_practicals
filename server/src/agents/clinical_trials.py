import datetime
from typing import Dict, Any
from src.agents.state import ResearchState
from src.mcp.client import mcp_client

async def clinical_trial_node(state: ResearchState) -> Dict[str, Any]:
    """Clinical Trial Agent: Searches trial registries via ClinicalTrials.gov MCP server."""
    disease = state["disease"]

    trials = await mcp_client.call_tool("clinical_trials", "search_trials", {
        "condition": disease,
        "phase": "Phase 2, Phase 3"
    })

    log_entry = {
        "agent_name": "Clinical Trial Agent",
        "action": "Queried ClinicalTrials.gov MCP for active Phase 2/3 studies",
        "status": "SUCCESS",
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "details": f"Found {len(trials)} relevant clinical trials."
    }

    return {
        "current_agent": "Clinical Trial Agent",
        "clinical_trials": trials,
        "step_logs": state.get("step_logs", []) + [log_entry]
    }
