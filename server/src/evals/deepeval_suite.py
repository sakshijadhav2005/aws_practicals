import pytest
from src.evals.ragas_eval import ragas_evaluator

@pytest.mark.asyncio
async def test_biomedical_synthesis_faithfulness():
    query = "Find biomarkers for early detection of Alzheimer's Disease"
    contexts = [
        "Plasma p-tau217 demonstrated high diagnostic accuracy (AUC 0.96) for preclinical Alzheimer disease.",
        "Bio-Hermes study validated blood-based p-tau217 against amyloid PET Centiloids."
    ]
    report = "Plasma p-tau217 is a validated preclinical biomarker with AUC 0.96 supported by the Bio-Hermes study."

    metrics = await ragas_evaluator.evaluate_research_synthesis(query, contexts, report)
    
    assert metrics["faithfulness"] >= 0.90, f"Faithfulness score failed threshold: {metrics['faithfulness']}"
    assert metrics["hallucination_risk"] <= 0.05, f"Hallucination risk exceeded threshold: {metrics['hallucination_risk']}"
    assert metrics["answer_relevance"] >= 0.85, f"Answer relevance below threshold: {metrics['answer_relevance']}"
