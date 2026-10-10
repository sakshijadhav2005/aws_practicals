from typing import List, Dict, Any, Optional
import re
from rank_bm25 import BM25Okapi
from src.retrieval.vector_store import vector_store

class HybridRetriever:
    def __init__(self):
        self.bm25_corpus: List[Dict[str, Any]] = []
        self.bm25_model: Optional[BM25Okapi] = None

    def tokenize(self, text: str) -> List[str]:
        return re.findall(r'\b\w+\b', text.lower())

    def index_documents(self, documents: List[Dict[str, Any]]):
        """Build BM25 index over documents: list of {'id', 'content', 'metadata'}."""
        self.bm25_corpus = documents
        tokenized_corpus = [self.tokenize(doc["content"]) for doc in documents]
        if tokenized_corpus:
            self.bm25_model = BM25Okapi(tokenized_corpus)

        # Ingest into vector store
        ids = [doc["id"] for doc in documents]
        texts = [doc["content"] for doc in documents]
        metas = [doc.get("metadata", {}) for doc in documents]
        vector_store.add_documents(ids=ids, documents=texts, metadatas=metas)

    def search_sparse(self, query: str, top_k: int = 10) -> List[Dict[str, Any]]:
        if not self.bm25_model or not self.bm25_corpus:
            return []
        tokenized_query = self.tokenize(query)
        scores = self.bm25_model.get_scores(tokenized_query)
        
        # Pair with document
        scored_docs = []
        for i, score in enumerate(scores):
            if score > 0:
                doc = dict(self.bm25_corpus[i])
                doc["score"] = float(score)
                scored_docs.append(doc)
                
        scored_docs.sort(key=lambda x: x["score"], reverse=True)
        return scored_docs[:top_k]

    def reciprocal_rank_fusion(
        self, 
        dense_results: List[Dict[str, Any]], 
        sparse_results: List[Dict[str, Any]], 
        k: int = 60,
        top_n: int = 10
    ) -> List[Dict[str, Any]]:
        """Reciprocal Rank Fusion (RRF) algorithm to blend dense and sparse ranking lists."""
        rrf_scores: Dict[str, float] = {}
        doc_lookup: Dict[str, Dict[str, Any]] = {}

        for rank, item in enumerate(dense_results):
            doc_id = item["id"]
            rrf_scores[doc_id] = rrf_scores.get(doc_id, 0.0) + (1.0 / (k + rank + 1))
            doc_lookup[doc_id] = item

        for rank, item in enumerate(sparse_results):
            doc_id = item["id"]
            rrf_scores[doc_id] = rrf_scores.get(doc_id, 0.0) + (1.0 / (k + rank + 1))
            if doc_id not in doc_lookup:
                doc_lookup[doc_id] = item

        # Sort by merged RRF score
        sorted_ids = sorted(rrf_scores.keys(), key=lambda x: rrf_scores[x], reverse=True)
        
        final_results = []
        for doc_id in sorted_ids[:top_n]:
            doc = doc_lookup[doc_id]
            doc["rrf_score"] = rrf_scores[doc_id]
            final_results.append(doc)
            
        return final_results

    async def search(self, query: str, top_k: int = 8, filter_metadata: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        """Run Hybrid Retrieval (Dense Vector + BM25 Sparse + RRF)."""
        dense_hits = vector_store.search_dense(query=query, top_k=top_k * 2, filter_metadata=filter_metadata)
        sparse_hits = self.search_sparse(query=query, top_k=top_k * 2)

        # Fuse
        fused = self.reciprocal_rank_fusion(dense_hits, sparse_hits, top_n=top_k)
        return fused

hybrid_retriever = HybridRetriever()
