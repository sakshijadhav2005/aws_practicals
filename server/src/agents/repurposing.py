import datetime
from typing import Dict, Any
from src.agents.state import ResearchState

async def repurposing_node(state: ResearchState) -> Dict[str, Any]:
    """Repurposing Agent: Identifies existing drugs that could be repurposed for the target disease."""
    disease = state["disease"]

    # Mocked repurposing logic based on the disease
    candidates = []
    
    if "alzheimer" in disease.lower():
        candidates = [
            {
                "drug_name": "Metformin",
                "original_indication": "Type 2 Diabetes",
                "repurposing_rationale": "Improves insulin resistance in the brain, which is linked to Alzheimer's pathology.",
                "phase": "Phase 2/3"
            },
            {
                "drug_name": "Sildenafil",
                "original_indication": "Erectile Dysfunction / Pulmonary Hypertension",
                "repurposing_rationale": "Reduces tau hyperphosphorylation and neuroinflammation via cGMP pathway.",
                "phase": "Phase 2"
            }
        ]
    else:
        candidates = [
            {
                "drug_name": "General Mock Drug A",
                "original_indication": "Hypertension",
                "repurposing_rationale": f"Potential off-target effects modulating {disease} pathways.",
                "phase": "Phase 1"
            }
        ]

    log_entry = {
        "agent_name": "Repurposing Agent",
        "action": "Generated drug repurposing candidates",
        "status": "SUCCESS",
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "details": f"Identified {len(candidates)} potential repurposing candidates."
    }

    return {
        "current_agent": "Repurposing Agent",
        "repurposing_candidates": candidates,
        "step_logs": state.get("step_logs", []) + [log_entry]
    }
