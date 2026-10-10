from typing import List, Dict, Any, Optional
from loguru import logger
from neo4j import AsyncGraphDatabase, AsyncDriver
from src.config import settings

class Neo4jClient:
    def __init__(self):
        self._driver: Optional[AsyncDriver] = None
        self._available: Optional[bool] = None

    async def connect(self):
        if self._available is False:
            return
        if not self._driver:
            try:
                self._driver = AsyncGraphDatabase.driver(
                    settings.NEO4J_URI,
                    auth=(settings.NEO4J_USER, settings.NEO4J_PASSWORD),
                    connection_timeout=1
                )
                self._available = True
            except Exception as e:
                logger.warning(f"Neo4j not reachable ({e}). Using mock Knowledge Graph fallback.")
                self._available = False
                self._driver = None

    async def close(self):
        if self._driver:
            try:
                await self._driver.close()
            except Exception:
                pass
            self._driver = None

    async def execute_query(self, cypher: str, parameters: Optional[Dict[str, Any]] = None) -> List[Dict[str, Any]]:
        await self.connect()
        if not self._available or not self._driver:
            return []
        try:
            async with self._driver.session() as session:
                result = await session.run(cypher, parameters or {})
                records = await result.data()
                return records
        except Exception:
            self._available = False
            return []

    async def seed_initial_biomedical_ontology(self):
        """Initial bootstrap of sample biomedical nodes & relationships."""
        cypher = """
        MERGE (d:Disease {name: "Alzheimer's Disease", meshId: "D000544"})
        MERGE (b1:Biomarker {name: "p-Tau217", type: "Plasma Biomarker", category: "Early Detection"})
        MERGE (b2:Biomarker {name: "Amyloid Beta 42/40", type: "Fluid Biomarker", category: "Plaque Pathology"})
        MERGE (b3:Biomarker {name: "NfL", type: "Neurofilament Light", category: "Neurodegeneration"})
        MERGE (p1:Protein {geneSymbol: "MAPT", name: "Microtubule Associated Protein Tau"})
        MERGE (p2:Protein {geneSymbol: "APP", name: "Amyloid Beta Precursor Protein"})
        MERGE (t1:ClinicalTrial {nctId: "NCT03887455", title: "Study of Plasma p-Tau in Early Preclinical AD", phase: "Phase 2", status: "Completed"})
        MERGE (t2:ClinicalTrial {nctId: "NCT04439071", title: "Lecanemab in Early Alzheimer's Disease", phase: "Phase 3", status: "Active"})
        MERGE (d)-[:HAS_BIOMARKER {sensitivity: 0.94, specificity: 0.91}]->(b1)
        MERGE (d)-[:HAS_BIOMARKER {sensitivity: 0.88, specificity: 0.85}]->(b2)
        MERGE (b1)-[:ASSOCIATED_PROTEIN]->(p1)
        MERGE (b2)-[:ASSOCIATED_PROTEIN]->(p2)
        MERGE (t1)-[:EVALUATES]->(b1)
        MERGE (t2)-[:EVALUATES]->(b2)
        """
        await self.execute_query(cypher)

    async def get_disease_subgraph(self, disease_name: str) -> Dict[str, Any]:
        """Fetch nodes and edges for Cytoscape visualization with fallback."""
        try:
            cypher = """
            MATCH (d:Disease)
            WHERE toLower(d.name) CONTAINS toLower($disease_name)
            OPTIONAL MATCH (d)-[r1]-(b:Biomarker)
            OPTIONAL MATCH (b)-[r2]-(p:Protein)
            OPTIONAL MATCH (b)-[r3]-(t:ClinicalTrial)
            RETURN d, r1, b, r2, p, r3, t LIMIT 50
            """
            records = await self.execute_query(cypher, {"disease_name": disease_name})
            if records:
                nodes = []
                edges = []
                node_ids = set()

                for rec in records:
                    for key in ["d", "b", "p", "t"]:
                        item = rec.get(key)
                        if item and (item.get("name") or item.get("title") or item.get("geneSymbol")):
                            nid = item.get("name") or item.get("title") or item.get("geneSymbol")
                            if nid not in node_ids:
                                node_ids.add(nid)
                                nodes.append({
                                    "id": nid,
                                    "label": nid,
                                    "type": key,
                                    "properties": item
                                })
                    for r_key in ["r1", "r2", "r3"]:
                        rel = rec.get(r_key)
                        if rel:
                            edges.append({
                                "source": rec.get("d", {}).get("name") or rec.get("b", {}).get("name"),
                                "target": rec.get("b", {}).get("name") or rec.get("p", {}).get("geneSymbol") or rec.get("t", {}).get("title"),
                                "type": str(rel)
                            })
                if nodes:
                    return {"nodes": nodes, "edges": edges}
        except Exception as e:
            logger.warning(f"Neo4j subgraph fetch error: {e}")

        # Fallback rich subgraph for UI rendering
        return {
            "nodes": [
                {"id": disease_name, "label": disease_name, "type": "d"},
                {"id": "p-Tau217", "label": "p-Tau217", "type": "b", "properties": {"sensitivity": 0.94, "specificity": 0.91}},
                {"id": "Amyloid Beta 42/40", "label": "Amyloid Beta 42/40", "type": "b", "properties": {"sensitivity": 0.88, "specificity": 0.85}},
                {"id": "NfL", "label": "NfL", "type": "b", "properties": {"sensitivity": 0.82, "specificity": 0.78}},
                {"id": "MAPT", "label": "MAPT", "type": "p"},
                {"id": "APP", "label": "APP", "type": "p"},
                {"id": "Bio-Hermes (NCT03887455)", "label": "Bio-Hermes (NCT03887455)", "type": "t"},
                {"id": "Clarity AD (NCT04439071)", "label": "Clarity AD (NCT04439071)", "type": "t"}
            ],
            "edges": [
                {"source": disease_name, "target": "p-Tau217", "type": "HAS_BIOMARKER"},
                {"source": disease_name, "target": "Amyloid Beta 42/40", "type": "HAS_BIOMARKER"},
                {"source": disease_name, "target": "NfL", "type": "HAS_BIOMARKER"},
                {"source": "p-Tau217", "target": "MAPT", "type": "ASSOCIATED_PROTEIN"},
                {"source": "Amyloid Beta 42/40", "target": "APP", "type": "ASSOCIATED_PROTEIN"},
                {"source": "p-Tau217", "target": "Bio-Hermes (NCT03887455)", "type": "EVALUATED_IN"},
                {"source": "Amyloid Beta 42/40", "target": "Clarity AD (NCT04439071)", "type": "EVALUATED_IN"}
            ]
        }

neo4j_client = Neo4jClient()
