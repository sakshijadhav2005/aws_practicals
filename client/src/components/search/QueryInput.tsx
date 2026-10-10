import React, { useState } from 'react';
import { Sparkles, ArrowRight, BookOpen, Dna, Activity } from 'lucide-react';

interface QueryInputProps {
  onDispatch: (disease: string, goal: string) => void;
  isLoading: boolean;
}

export const QueryInput: React.FC<QueryInputProps> = ({ onDispatch, isLoading }) => {
  const [disease, setDisease] = useState("Alzheimer's Disease");
  const [goal, setGoal] = useState("Identify validated plasma biomarkers for early preclinical detection and summarize Phase 3 clinical trial outcomes.");

  const handleSubmit = (e: React.FormEvent) => {
    e.preventDefault();
    if (!disease.trim() || !goal.trim() || isLoading) return;
    onDispatch(disease, goal);
  };

  const setPreset = (d: string, g: string) => {
    setDisease(d);
    setGoal(g);
  };

  return (
    <div className="glass-panel p-6 sm:p-8 rounded-2xl border border-white/10 shadow-2xl relative overflow-hidden">
      {/* Background glow accents */}
      <div className="absolute top-0 right-0 w-96 h-96 bg-cyan-500/10 rounded-full blur-3xl pointer-events-none -mr-20 -mt-20"></div>
      <div className="absolute bottom-0 left-0 w-96 h-96 bg-indigo-500/10 rounded-full blur-3xl pointer-events-none -ml-20 -mb-20"></div>

      <div className="relative z-10">
        <div className="flex items-center gap-2 mb-2 text-cyan-400 font-semibold text-sm tracking-wide uppercase">
          <Sparkles className="w-4 h-4" />
          <span>Autonomous Multi-Agent Investigation</span>
        </div>
        <h2 className="text-2xl sm:text-3xl font-bold tracking-tight text-white mb-2">
          Biomedical Research Intelligence Directive
        </h2>
        <p className="text-slate-400 text-sm mb-6">
          Formulate your target condition and research goal. Seven specialized LangGraph agents will orchestrate PubMed MCP, ClinicalTrials.gov MCP, and Neo4j GraphRAG.
        </p>

        {/* Quick Benchmark Presets */}
        <div className="flex flex-wrap items-center gap-2 mb-6">
          <span className="text-xs text-slate-400 font-medium">Quick Benchmarks:</span>
          <button
            type="button"
            onClick={() => setPreset("Alzheimer's Disease", "Find validated plasma biomarkers for early preclinical detection and evaluate ARIA safety signals in Phase 3 trials.")}
            className="flex items-center gap-1.5 px-3 py-1 rounded-lg text-xs bg-slate-800/80 hover:bg-slate-700/80 text-slate-200 border border-slate-700 transition"
          >
            <Activity className="w-3.5 h-3.5 text-cyan-400" />
            <span>Alzheimer's Preclinical Biomarkers</span>
          </button>
          <button
            type="button"
            onClick={() => setPreset("Triple-Negative Breast Cancer (TNBC)", "Identify novel ADC (Antibody-Drug Conjugate) targets, biomarker resistance pathways, and ongoing Phase 2 trials.")}
            className="flex items-center gap-1.5 px-3 py-1 rounded-lg text-xs bg-slate-800/80 hover:bg-slate-700/80 text-slate-200 border border-slate-700 transition"
          >
            <Dna className="w-3.5 h-3.5 text-indigo-400" />
            <span>TNBC Target Discovery</span>
          </button>
          <button
            type="button"
            onClick={() => setPreset("Parkinson's Disease", "Review alpha-synuclein seed amplification assays (SAA) and neuroprotective clinical trial candidates.")}
            className="flex items-center gap-1.5 px-3 py-1 rounded-lg text-xs bg-slate-800/80 hover:bg-slate-700/80 text-slate-200 border border-slate-700 transition"
          >
            <BookOpen className="w-3.5 h-3.5 text-emerald-400" />
            <span>Parkinson's Synuclein Assay</span>
          </button>
        </div>

        <form onSubmit={handleSubmit} className="space-y-4">
          <div className="grid grid-cols-1 md:grid-cols-3 gap-4">
            {/* Target Disease Field */}
            <div className="md:col-span-1">
              <label className="block text-xs font-semibold text-slate-300 uppercase tracking-wider mb-2">
                Disease / Indication
              </label>
              <input
                type="text"
                value={disease}
                onChange={(e) => setDisease(e.target.value)}
                placeholder="e.g. Alzheimer's Disease"
                disabled={isLoading}
                className="w-full px-4 py-3 bg-slate-950/70 border border-slate-800 rounded-xl text-white placeholder-slate-500 focus:outline-none focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500 transition text-sm"
              />
            </div>

            {/* Research Goal Field */}
            <div className="md:col-span-2">
              <label className="block text-xs font-semibold text-slate-300 uppercase tracking-wider mb-2">
                Specific Research Objective & Synthesis Goal
              </label>
              <input
                type="text"
                value={goal}
                onChange={(e) => setGoal(e.target.value)}
                placeholder="e.g. Find biomarkers for early detection and evaluate safety profiles..."
                disabled={isLoading}
                className="w-full px-4 py-3 bg-slate-950/70 border border-slate-800 rounded-xl text-white placeholder-slate-500 focus:outline-none focus:border-cyan-500 focus:ring-1 focus:ring-cyan-500 transition text-sm"
              />
            </div>
          </div>

          <div className="flex items-center justify-between pt-2">
            <div className="text-xs text-slate-500 flex items-center gap-1.5">
              <span className="w-1.5 h-1.5 rounded-full bg-cyan-400"></span>
              <span>Input Guardrails & NeMo Safety Filtering Enabled</span>
            </div>

            <button
              type="submit"
              disabled={isLoading || !disease.trim() || !goal.trim()}
              className="gradient-btn px-6 py-3 rounded-xl text-white font-medium text-sm flex items-center gap-2 shadow-lg shadow-cyan-500/20 disabled:opacity-50 disabled:cursor-not-allowed cursor-pointer"
            >
              {isLoading ? (
                <>
                  <div className="w-4 h-4 border-2 border-white/30 border-t-white rounded-full animate-spin"></div>
                  <span>Orchestrating Agents...</span>
                </>
              ) : (
                <>
                  <span>Dispatch Multi-Agent Pipeline</span>
                  <ArrowRight className="w-4 h-4" />
                </>
              )}
            </button>
          </div>
        </form>
      </div>
    </div>
  );
};
