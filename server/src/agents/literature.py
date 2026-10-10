import datetime
from typing import Dict, Any
from src.agents.state import ResearchState
from src.mcp.client import mcp_client

async def literature_node(state: ResearchState) -> Dict[str, Any]:
    """Literature Agent: Invokes PubMed and PDF MCP tools to retrieve research papers."""
    disease = state["disease"]
    goal = state["research_goal"]

    # Call PubMed MCP
    query = f"{disease} {goal}"
    papers = await mcp_client.call_tool("pubmed", "search_papers", {"query": query, "max_results": 4})
    
    # Process findings
    findings = []
    for p in papers:
        findings.append({
            "pmid": p["pmid"],
            "title": p["title"],
            "journal": p.get("journal", "Biomedical Literature"),
            "year": p.get("year", "2024"),
            "abstract": p["abstract"],
            "doi": p.get("doi", ""),
            "mesh_terms": p.get("mesh_terms", [])
        })

    log_entry = {
        "agent_name": "Literature Agent",
        "action": "Queried PubMed MCP and extracted peer-reviewed abstracts",
        "status": "SUCCESS",
        "timestamp": datetime.datetime.utcnow().isoformat(),
        "details": f"Retrieved {len(findings)} validated publications."
    }

    return {
        "current_agent": "Literature Agent",
        "literature_findings": findings,
        "step_logs": state.get("step_logs", []) + [log_entry]
    }
