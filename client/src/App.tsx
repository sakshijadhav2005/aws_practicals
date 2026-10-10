import React, { useState } from 'react';
import { Navbar } from './components/layout/Navbar';
import { QueryInput } from './components/search/QueryInput';
import { AgentTimeline } from './components/agent-timeline/AgentTimeline';
import { KnowledgeGraphView } from './components/graph-view/KnowledgeGraphView';
import { ReportViewer } from './components/report/ReportViewer';
import { AgentStep, ResearchReport, KnowledgeGraphData } from './types';
import { dispatchResearchQuery, subscribeToAgentStream, fetchKnowledgeGraph } from './api/client';
import { AlertCircle } from 'lucide-react';

export const App: React.FC = () => {
  const [activeDisease, setActiveDisease] = useState<string>("Alzheimer's Disease");
  const [isLoading, setIsLoading] = useState<boolean>(false);
  const [agentSteps, setAgentSteps] = useState<AgentStep[]>([]);
  const [report, setReport] = useState<ResearchReport | null>(null);
  const [graphData, setGraphData] = useState<KnowledgeGraphData | null>(null);
  const [errorMessage, setErrorMessage] = useState<string | null>(null);

  const handleDispatch = async (disease: string, goal: string) => {
    setIsLoading(true);
    setErrorMessage(null);
    setAgentSteps([]);
    setReport(null);
    setActiveDisease(disease);

    try {
      // 1. Dispatch multi-agent job to backend
      const response = await dispatchResearchQuery(disease, goal);
      const sessionId = response.session_id;

      // 2. Fetch Knowledge Graph in parallel
      fetchKnowledgeGraph(disease)
        .then(data => setGraphData(data))
        .catch(err => console.warn("Knowledge graph fetch note:", err));

      // 3. Listen to SSE live agent step events
      subscribeToAgentStream(
        sessionId,
        (step) => {
          setAgentSteps(prev => {
            if (prev.some(s => s.agent_name === step.agent_name)) {
              return prev.map(s => s.agent_name === step.agent_name ? step : s);
            }
            return [...prev, step];
          });
        },
        (finalReport) => {
          setReport(finalReport);
          setIsLoading(false);
        },
        (err) => {
          setErrorMessage(err);
          setIsLoading(false);
        }
      );
    } catch (err: any) {
      setErrorMessage(err.message || "Failed to orchestrate research pipeline");
      setIsLoading(false);
    }
  };

  return (
    <div className="min-h-screen flex flex-col bg-[#090d16] text-slate-100">
      <Navbar />

      <main className="flex-1 max-w-7xl w-full mx-auto px-4 sm:px-6 py-8 space-y-8">
        {/* Error Alert */}
        {errorMessage && (
          <div className="p-4 rounded-xl bg-rose-950/60 border border-rose-800 text-rose-300 flex items-center gap-3">
            <AlertCircle className="w-5 h-5 shrink-0" />
            <span className="text-sm font-medium">{errorMessage}</span>
          </div>
        )}

        {/* Query Input Box */}
        <QueryInput onDispatch={handleDispatch} isLoading={isLoading} />

        {/* Live LangGraph Multi-Agent Visualizer */}
        {(agentSteps.length > 0 || isLoading) && (
          <AgentTimeline steps={agentSteps} isLoading={isLoading} />
        )}

        {/* Interactive Neo4j Knowledge Graph */}
        {graphData && (
          <KnowledgeGraphView graphData={graphData} disease={activeDisease} />
        )}

        {/* Final Synthesized Research Report */}
        {report && (
          <ReportViewer report={report} />
        )}
      </main>

      {/* Footer */}
      <footer className="border-t border-white/5 py-6 text-center text-xs text-slate-500">
        <p>PharmaMind AI Enterprise &copy; 2026. Built with LangGraph, Model Context Protocol (MCP), Tri-RAG, Neo4j, and LiteLLM.</p>
      </footer>
    </div>
  );
};
export default App;
