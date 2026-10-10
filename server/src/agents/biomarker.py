import datetime
from typing import Dict, Any
from src.agents.state import ResearchState
from src.retrieval.graph_rag import graph_rag

async def biomarker_node(state: ResearchState) -> Dict[str, Any]:
    """Biomarker Agent: Identifies biomarkers, pathways, and protein associations using GraphRAG."""
    disease = state["disease"]

    pathway_records = await graph_rag.query_biomarker_pathways(disease)
    graph_summary = await graph_rag.get_community_summary(disease)

    biomarkers = []
    for rec in pathway_records:
        biomarkers.append({
            "name": rec.get("biomarker"),
            "type": rec.get("biomarker_type"),
            "category": rec.get("category"),
            "sensitivity": rec.get("sensitivity"),
            "specificity": rec.get("specificity"),
            "gene": rec.get("gene_symbol"),
            "protein": rec.get("protein_name")
        })

    log_entry = {
        "agent_name": "Biomarker Agent",
        "action": "Traversed Neo4j GraphRAG for biomarker-pathway relationships",
        "status": "SUCCESS",
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "details": f"Identified {len(biomarkers)} diagnostic/prognostic biomarkers."
    }

    return {
        "current_agent": "Biomarker Agent",
        "biomarkers": biomarkers,
        "graph_context": graph_summary,
        "step_logs": state.get("step_logs", []) + [log_entry]
    }
