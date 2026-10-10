import { ResearchReport, AgentStep, KnowledgeGraphData } from '../types';

const API_BASE = '/api';

export async function dispatchResearchQuery(disease: string, researchGoal: string): Promise<{ session_id: string; status: string }> {
  const res = await fetch(`${API_BASE}/research/dispatch`, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ disease, research_goal: researchGoal })
  });

  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: 'Failed to dispatch research query' }));
    throw new Error(err.detail || 'Failed to dispatch research query');
  }

  return res.json();
}

export async function fetchReport(sessionId: string): Promise<{ status: string; report?: ResearchReport; step_logs?: AgentStep[] }> {
  const res = await fetch(`${API_BASE}/research/report/${sessionId}`);
  if (!res.ok) {
    throw new Error('Failed to fetch research report');
  }
  return res.json();
}

export async function fetchKnowledgeGraph(disease: string): Promise<KnowledgeGraphData> {
  const res = await fetch(`${API_BASE}/graph/${encodeURIComponent(disease)}`);
  if (!res.ok) {
    throw new Error('Failed to fetch knowledge graph');
  }
  return res.json();
}

export function subscribeToAgentStream(
  sessionId: string,
  onStepUpdate: (step: AgentStep) => void,
  onCompleted: (report: ResearchReport) => void,
  onError: (err: string) => void
): () => void {
  const eventSource = new EventSource(`${API_BASE}/research/stream/${sessionId}`);

  eventSource.onmessage = (event) => {
    try {
      const data = JSON.parse(event.data);
      if (data.type === 'STEP_UPDATE' && data.step) {
        onStepUpdate(data.step);
      } else if (data.type === 'COMPLETED' && data.report) {
        onCompleted(data.report);
        eventSource.close();
      } else if (data.type === 'FAILED' || data.type === 'ERROR') {
        onError(data.error || 'Agent workflow execution failed');
        eventSource.close();
      }
    } catch (e) {
      console.error('Error parsing SSE stream message', e);
    }
  };

  eventSource.onerror = () => {
    // If connection drops after completion, fail silently or close
    eventSource.close();
  };

  return () => {
    eventSource.close();
  };
}
