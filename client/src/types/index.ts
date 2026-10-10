export interface AgentStep {
  agent_name: string;
  action: string;
  status: 'SUCCESS' | 'RUNNING' | 'FAILED';
  timestamp: string;
  details?: string;
}

export interface Citation {
  id: string;
  type: 'PUBMED' | 'CLINICAL_TRIAL' | 'DOI';
  title: string;
  journal?: string;
  doi?: string;
  verified?: boolean;
}

export interface EvidenceRow {
  "Biomarker / Candidate": string;
  "Target / Pathway": string;
  "Diagnostic Value": string;
  "Supporting Trial": string;
  "GRADE Confidence": 'HIGH' | 'MODERATE' | 'LOW';
}

export interface TrialSummaryItem {
  "NCT ID": string;
  "Title": string;
  "Phase": string;
  "Outcome": string;
}

export interface SafetySignal {
  category: string;
  signal: string;
  severity: string;
  frequency: string;
  monitoring_protocol: string;
  source: string;
}

export interface RepurposingCandidate {
  drug_name: string;
  original_indication: string;
  repurposing_rationale: string;
  phase: string;
}

export interface ResearchReport {
  title: string;
  executive_summary: string;
  key_findings: string[];
  evidence_table: EvidenceRow[];
  clinical_trial_summary: TrialSummaryItem[];
  safety_summary: SafetySignal[];
  repurposing_candidates?: RepurposingCandidate[];
  research_gaps: string[];
  citations: Citation[];
  confidence_score: number;
  guardrails_status?: string;
}

export interface GraphNode {
  id: string;
  label: string;
  type: 'd' | 'b' | 'p' | 't'; // disease, biomarker, protein, trial
  properties?: Record<string, any>;
}

export interface GraphEdge {
  source: string;
  target: string;
  type: string;
}

export interface KnowledgeGraphData {
  nodes: GraphNode[];
  edges: GraphEdge[];
}
