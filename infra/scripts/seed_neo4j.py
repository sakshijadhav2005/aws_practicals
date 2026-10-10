"""
PharmaMind AI - Neo4j Biomedical Knowledge Graph Seeder Script
Populates Disease, Biomarker, Target Protein, and Clinical Trial nodes & relationships.
"""
import asyncio
from neo4j import AsyncGraphDatabase
import os

NEO4J_URI = os.getenv("NEO4J_URI", "bolt://localhost:7687")
NEO4J_USER = os.getenv("NEO4J_USER", "neo4j")
NEO4J_PASSWORD = os.getenv("NEO4J_PASSWORD", "pharmamind_password")

SEED_CYPHER = """
// 1. Diseases
MERGE (ad:Disease {name: "Alzheimer's Disease", meshId: "D000544", category: "Neurodegenerative"})
MERGE (tnbc:Disease {name: "Triple-Negative Breast Cancer", meshId: "D064726", category: "Oncology"})
MERGE (pd:Disease {name: "Parkinson's Disease", meshId: "D010300", category: "Neurodegenerative"})

// 2. Biomarkers
MERGE (ptau:Biomarker {name: "p-Tau217", type: "Plasma Phosphorylated Tau", diagnosticUtility: "Preclinical Amyloid Detection"})
MERGE (abeta:Biomarker {name: "Amyloid Beta 42/40", type: "Plasma Ratio", diagnosticUtility: "Plaque Pathology"})
MERGE (nfl:Biomarker {name: "NfL", type: "Neurofilament Light", diagnosticUtility: "Axonal Damage / Progression"})
MERGE (trop2:Biomarker {name: "TROP2", type: "Cell Surface Antigen", diagnosticUtility: "ADC Target Expression"})
MERGE (asyn:Biomarker {name: "alpha-Synuclein SAA", type: "Seed Amplification", diagnosticUtility: "Early Synucleinopathy"})

// 3. Proteins & Genes
MERGE (mapt:Protein {geneSymbol: "MAPT", name: "Microtubule Associated Protein Tau", uniprotId: "P10636"})
MERGE (app:Protein {geneSymbol: "APP", name: "Amyloid Beta Precursor Protein", uniprotId: "P05067"})
MERGE (tacstd2:Protein {geneSymbol: "TACSTD2", name: "Tumor-Associated Calcium Signal Transducer 2", uniprotId: "P09758"})
MERGE (snca:Protein {geneSymbol: "SNCA", name: "Synuclein Alpha", uniprotId: "P37840"})

// 4. Clinical Trials
MERGE (t1:ClinicalTrial {nctId: "NCT03887455", title: "Bio-Hermes Preclinical AD Study", phase: "Validation", status: "Completed"})
MERGE (t2:ClinicalTrial {nctId: "NCT04439071", title: "Lecanemab Phase 3 Clarity AD", phase: "Phase 3", status: "Active"})
MERGE (t3:ClinicalTrial {nctId: "NCT03927287", title: "Sacituzumab Govitecan in Metastatic TNBC", phase: "Phase 3", status: "Completed"})

// 5. Connect Relationships
MERGE (ad)-[:HAS_BIOMARKER {sensitivity: 0.94, specificity: 0.91}]->(ptau)
MERGE (ad)-[:HAS_BIOMARKER {sensitivity: 0.88, specificity: 0.85}]->(abeta)
MERGE (ad)-[:HAS_BIOMARKER {sensitivity: 0.82, specificity: 0.78}]->(nfl)
MERGE (tnbc)-[:HAS_BIOMARKER {sensitivity: 0.90, specificity: 0.87}]->(trop2)
MERGE (pd)-[:HAS_BIOMARKER {sensitivity: 0.89, specificity: 0.93}]->(asyn)

MERGE (ptau)-[:ASSOCIATED_PROTEIN]->(mapt)
MERGE (abeta)-[:ASSOCIATED_PROTEIN]->(app)
MERGE (trop2)-[:ASSOCIATED_PROTEIN]->(tacstd2)
MERGE (asyn)-[:ASSOCIATED_PROTEIN]->(snca)

MERGE (t1)-[:EVALUATES]->(ptau)
MERGE (t2)-[:EVALUATES]->(abeta)
MERGE (t3)-[:EVALUATES]->(trop2)
"""

async def seed_graph():
    print(f"Connecting to Neo4j at {NEO4J_URI}...")
    driver = AsyncGraphDatabase.driver(NEO4J_URI, auth=(NEO4J_USER, NEO4J_PASSWORD))
    async with driver.session() as session:
        await session.run(SEED_CYPHER)
        print("Biomedical Knowledge Graph seeded successfully!")
    await driver.close()

if __name__ == "__main__":
    asyncio.run(seed_graph())
