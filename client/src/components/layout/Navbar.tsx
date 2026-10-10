import React from 'react';
import { Activity, ShieldCheck, Cpu, Database, Network } from 'lucide-react';

export const Navbar: React.FC = () => {
  return (
    <header className="w-full border-b border-white/10 bg-[#090d16]/90 backdrop-blur-md sticky top-0 z-50">
      <div className="max-w-7xl mx-auto px-6 h-18 flex items-center justify-between">
        {/* Brand & Logo */}
        <div className="flex items-center gap-3">
          <div className="w-10 h-10 rounded-xl bg-gradient-to-tr from-cyan-500 to-indigo-600 flex items-center justify-center shadow-lg shadow-cyan-500/20">
            <Activity className="w-5 h-5 text-white" />
          </div>
          <div>
            <div className="flex items-center gap-2">
              <h1 className="text-xl font-bold tracking-tight text-white">PharmaMind<span className="text-cyan-400">.AI</span></h1>
              <span className="px-2 py-0.5 text-[10px] font-semibold tracking-wide uppercase bg-cyan-950/80 text-cyan-300 border border-cyan-800/60 rounded-full">
                Enterprise v1.0
              </span>
            </div>
            <p className="text-xs text-slate-400">Biomedical Research Intelligence Platform</p>
          </div>
        </div>

        {/* Architecture Feature Badges */}
        <div className="hidden lg:flex items-center gap-3 text-xs">
          <div className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-slate-900/80 border border-slate-800 text-slate-300">
            <Cpu className="w-3.5 h-3.5 text-cyan-400" />
            <span>7-Agent LangGraph</span>
          </div>
          <div className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-slate-900/80 border border-slate-800 text-slate-300">
            <Network className="w-3.5 h-3.5 text-indigo-400" />
            <span>Tri-RAG (Graph + Hybrid + Agentic)</span>
          </div>
          <div className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-slate-900/80 border border-slate-800 text-slate-300">
            <Database className="w-3.5 h-3.5 text-emerald-400" />
            <span>MCP Protocol Layer</span>
          </div>
          <div className="flex items-center gap-1.5 px-3 py-1.5 rounded-lg bg-slate-900/80 border border-slate-800 text-slate-300">
            <ShieldCheck className="w-3.5 h-3.5 text-rose-400" />
            <span>Guardrails & Evals</span>
          </div>
        </div>

        {/* Gateway & System Status */}
        <div className="flex items-center gap-3">
          <div className="flex items-center gap-2 px-3 py-1 rounded-full bg-emerald-950/60 border border-emerald-800/50 text-emerald-400 text-xs font-medium">
            <span className="w-2 h-2 rounded-full bg-emerald-400 animate-pulse"></span>
            <span>LLM Gateway Active</span>
          </div>
        </div>
      </div>
    </header>
  );
};
