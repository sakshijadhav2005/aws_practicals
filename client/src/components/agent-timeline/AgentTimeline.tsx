import React from 'react';
import { AgentStep } from '../../types';
import { CheckCircle2, CircleDashed, Bot, BookOpen, Stethoscope, Dna, ShieldAlert, Scale, FileText } from 'lucide-react';

interface AgentTimelineProps {
  steps: AgentStep[];
  isLoading: boolean;
}

const AGENT_META = [
  { name: 'Coordinator Agent', icon: Bot, role: 'Deconstruction & Task Graph' },
  { name: 'Literature Agent', icon: BookOpen, role: 'PubMed MCP & Abstract Parser' },
  { name: 'Clinical Trial Agent', icon: Stethoscope, role: 'ClinicalTrials.gov Registry' },
  { name: 'Biomarker Agent', icon: Dna, role: 'Neo4j GraphRAG & Pathway Map' },
  { name: 'Safety Agent', icon: ShieldAlert, role: 'FDA Alerts & Pharmacovigilance' },
  { name: 'Evidence Agent', icon: Scale, role: 'Consensus & GRADE Scoring' },
  { name: 'Report Agent', icon: FileText, role: 'Intelligence Synthesis & Evals' }
];

export const AgentTimeline: React.FC<AgentTimelineProps> = ({ steps, isLoading }) => {
  const executedAgentNames = new Set(steps.map(s => s.agent_name));

  return (
    <div className="glass-panel p-6 rounded-2xl border border-white/10">
      <div className="flex items-center justify-between mb-4">
        <div>
          <h3 className="text-base font-bold text-white flex items-center gap-2">
            <Bot className="w-5 h-5 text-cyan-400" />
            <span>LangGraph Multi-Agent Execution Pipeline</span>
          </h3>
          <p className="text-xs text-slate-400">Deterministic state graph transitions and real-time MCP tool invocations</p>
        </div>
        {isLoading && (
          <div className="flex items-center gap-2 px-3 py-1 bg-cyan-950/60 border border-cyan-800/40 text-cyan-300 rounded-full text-xs animate-pulse">
            <CircleDashed className="w-3.5 h-3.5 animate-spin" />
            <span>Agent Active</span>
          </div>
        )}
      </div>

      <div className="grid grid-cols-1 md:grid-cols-7 gap-3 pt-2">
        {AGENT_META.map((meta, idx) => {
          const isDone = executedAgentNames.has(meta.name);
          const currentStep = steps.find(s => s.agent_name === meta.name);
          const Icon = meta.icon;

          return (
            <div
              key={meta.name}
              className={`p-3.5 rounded-xl border transition-all duration-300 flex flex-col justify-between ${
                isDone
                  ? 'bg-slate-900/90 border-cyan-500/40 shadow-md shadow-cyan-500/5'
                  : isLoading && idx === steps.length
                  ? 'bg-cyan-950/30 border-cyan-400/80 animate-pulse'
                  : 'bg-slate-950/40 border-slate-800/60 opacity-60'
              }`}
            >
              <div>
                <div className="flex items-center justify-between mb-2">
                  <div className={`p-2 rounded-lg ${isDone ? 'bg-cyan-500/20 text-cyan-400' : 'bg-slate-800 text-slate-400'}`}>
                    <Icon className="w-4 h-4" />
                  </div>
                  {isDone ? (
                    <CheckCircle2 className="w-4 h-4 text-emerald-400" />
                  ) : isLoading && idx === steps.length ? (
                    <CircleDashed className="w-4 h-4 text-cyan-400 animate-spin" />
                  ) : (
                    <span className="text-[10px] font-mono text-slate-500">#{idx + 1}</span>
                  )}
                </div>

                <div className="text-xs font-semibold text-white truncate" title={meta.name}>
                  {meta.name}
                </div>
                <div className="text-[10px] text-slate-400 truncate" title={meta.role}>
                  {meta.role}
                </div>
              </div>

              {currentStep?.details && (
                <div className="mt-2 pt-2 border-t border-slate-800/80 text-[10px] text-cyan-300/80 line-clamp-2" title={currentStep.details}>
                  {currentStep.details}
                </div>
              )}
            </div>
          );
        })}
      </div>
    </div>
  );
};
