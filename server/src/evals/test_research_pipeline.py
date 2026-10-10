import pytest
from src.agents.graph import research_graph
from src.guardrails.input_guardrails import input_guardrail

@pytest.mark.asyncio
async def test_full_research_pipeline_execution():
    disease = "Alzheimer's Disease"
    goal = "Find validated plasma biomarkers for early detection"

    # 1. Test Input Guardrail
    is_valid, _ = input_guardrail.validate_request(disease, goal)
    assert is_valid is True

    # 2. Test LangGraph Execution
    initial_state = {
        "session_id": "test-session-123",
        "disease": disease,
        "research_goal": goal,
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

    result = await research_graph.ainvoke(initial_state)

    # 3. Assertions on Multi-Agent Pipeline Output
    assert len(result["planned_subtasks"]) > 0
    assert len(result["literature_findings"]) > 0
    assert len(result["clinical_trials"]) > 0
    assert len(result["biomarkers"]) > 0
    assert len(result["safety_signals"]) > 0
    assert len(result["evidence_items"]) > 0
    assert result["report"] is not None

    report = result["report"]
    assert "executive_summary" in report
    assert len(report["key_findings"]) > 0
    assert len(report["evidence_table"]) > 0
    assert len(report["citations"]) > 0
    assert report["guardrails_status"] == "PASSED"
