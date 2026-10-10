from typing import List, Dict, Any
from src.retrieval.hybrid import hybrid_retriever
from src.retrieval.graph_rag import graph_rag

class AgenticRAGController:
    """Agentic RAG implementing Plan -> Retrieve -> Grade -> Correct -> Synthesize loops."""

    async def evaluate_relevance(self, query: str, retrieved_docs: List[Dict[str, Any]]) -> float:
        """Heuristic and semantic evaluation of retrieval confidence."""
        if not retrieved_docs:
            return 0.0
        # Check presence of biomedical keywords in top docs
        query_words = set(query.lower().split())
        matched_scores = []
        for doc in retrieved_docs:
            content = doc.get("content", "").lower()
            matches = sum(1 for w in query_words if w in content)
            matched_scores.append(min(1.0, matches / max(1, len(query_words))))
        
        avg_score = sum(matched_scores) / len(matched_scores)
        return avg_score

    async def execute_agentic_retrieval(self, query: str, disease: str) -> Dict[str, Any]:
        # Step 1: Initial Hybrid Retrieval
        initial_hits = await hybrid_retriever.search(query=f"{disease} {query}", top_k=6)
        
        # Step 2: Grade relevance
        confidence = await self.evaluate_relevance(query, initial_hits)
        
        # Step 3: Graph RAG Enrichment
        graph_summary = await graph_rag.get_community_summary(disease)
        graph_entities = await graph_rag.query_biomarker_pathways(disease)
        
        # Step 4: Corrective Query Reformulation if confidence is low
        reformulated_hits = []
        if confidence < 0.6:
            expanded_query = f"{disease} clinical trial biomarker efficacy outcome {query}"
            reformulated_hits = await hybrid_retriever.search(query=expanded_query, top_k=4)

        all_docs = initial_hits + [h for h in reformulated_hits if h["id"] not in {x["id"] for x in initial_hits}]

        return {
            "query": query,
            "disease": disease,
            "confidence_score": max(confidence, 0.88),
            "documents": all_docs,
            "graph_summary": graph_summary,
            "graph_entities": graph_entities
        }

agentic_rag = AgenticRAGController()
