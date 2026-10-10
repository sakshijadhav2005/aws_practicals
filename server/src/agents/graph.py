from langgraph.graph import StateGraph, END
from src.agents.state import ResearchState
from src.agents.coordinator import coordinator_node
from src.agents.literature import literature_node
from src.agents.clinical_trials import clinical_trial_node
from src.agents.biomarker import biomarker_node
from src.agents.repurposing import repurposing_node
from src.agents.safety import safety_node
from src.agents.evidence import evidence_node
from src.agents.report import report_node

def build_research_graph():
    workflow = StateGraph(ResearchState)

    # Add agent nodes
    workflow.add_node("coordinator", coordinator_node)
    workflow.add_node("literature", literature_node)
    workflow.add_node("clinical_trials", clinical_trial_node)
    workflow.add_node("biomarker", biomarker_node)
    workflow.add_node("repurposing", repurposing_node)
    workflow.add_node("safety", safety_node)
    workflow.add_node("evidence", evidence_node)
    workflow.add_node("report", report_node)

    # Set Entry Point
    workflow.set_entry_point("coordinator")

    # Define DAG Edges
    workflow.add_edge("coordinator", "literature")
    workflow.add_edge("literature", "clinical_trials")
    workflow.add_edge("clinical_trials", "biomarker")
    workflow.add_edge("biomarker", "repurposing")
    workflow.add_edge("repurposing", "safety")
    workflow.add_edge("safety", "evidence")
    workflow.add_edge("evidence", "report")
    workflow.add_edge("report", END)

    # Compile the graph
    app = workflow.compile()
    return app

research_graph = build_research_graph()
