from typing import List, Dict, Any, Optional
import chromadb
from chromadb.config import Settings as ChromaSettings
from src.config import settings

class VectorStoreManager:
    def __init__(self):
        self.client = None
        self.collection = None

    def initialize(self):
        try:
            self.client = chromadb.HttpClient(
                host=settings.CHROMA_HOST,
                port=settings.CHROMA_PORT,
                settings=ChromaSettings(allow_reset=True, anonymized_telemetry=False)
            )
            self.collection = self.client.get_or_create_collection(
                name="biomedical_corpus",
                metadata={"description": "PubMed, Trials, and Biomarker abstracts"}
            )
        except Exception:
            # Fallback to in-memory EphemeralClient for local standalone testing
            self.client = chromadb.EphemeralClient()
            self.collection = self.client.get_or_create_collection(
                name="biomedical_corpus",
                metadata={"description": "In-memory test collection"}
            )

    def add_documents(self, ids: List[str], documents: List[str], metadatas: List[Dict[str, Any]]):
        if not self.collection:
            self.initialize()
        self.collection.upsert(
            ids=ids,
            documents=documents,
            metadatas=metadatas
        )

    def search_dense(self, query: str, top_k: int = 10, filter_metadata: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        if not self.collection:
            self.initialize()
        results = self.collection.query(
            query_texts=[query],
            n_results=top_k,
            where=filter_metadata
        )
        hits = []
        if results and results.get("ids") and len(results["ids"]) > 0:
            for i, doc_id in enumerate(results["ids"][0]):
                hits.append({
                    "id": doc_id,
                    "content": results["documents"][0][i],
                    "metadata": results["metadatas"][0][i] if results.get("metadatas") else {},
                    "distance": results["distances"][0][i] if results.get("distances") else 0.0,
                    "score": 1.0 - (results["distances"][0][i] if results.get("distances") else 0.0)
                })
        return hits

vector_store = VectorStoreManager()
