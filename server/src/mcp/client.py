from typing import Dict, Any, List
from src.mcp.pubmed_server import pubmed_mcp
from src.mcp.trials_server import trials_mcp
from src.mcp.pdf_server import pdf_mcp

class MCPClientPool:
    """Unified client for invoking tools exposed across Model Context Protocol servers."""

    async def call_tool(self, server_name: str, tool_name: str, arguments: Dict[str, Any]) -> Any:
        if server_name == "pubmed":
            if tool_name == "search_papers":
                return await pubmed_mcp.search_papers(
                    query=arguments.get("query", ""),
                    max_results=arguments.get("max_results", 5)
                )
            elif tool_name == "fetch_abstract":
                return await pubmed_mcp.fetch_abstract_by_pmid(pmid=arguments.get("pmid", ""))

        elif server_name == "clinical_trials":
            if tool_name == "search_trials":
                return await trials_mcp.search_clinical_trials(
                    condition=arguments.get("condition", ""),
                    phase=arguments.get("phase", "Phase 3")
                )
            elif tool_name == "fetch_trial_details":
                return await trials_mcp.fetch_trial_details(nct_id=arguments.get("nct_id", ""))

        elif server_name == "pdf":
            if tool_name == "parse_pdf":
                return await pdf_mcp.parse_biomedical_pdf(file_name=arguments.get("file_name", ""))

        raise ValueError(f"Unknown MCP tool: {server_name}.{tool_name}")

mcp_client = MCPClientPool()
