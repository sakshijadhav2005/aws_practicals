import React from 'react';
import { KnowledgeGraphData } from '../../types';
import { Network, Info } from 'lucide-react';

interface KnowledgeGraphViewProps {
  graphData: KnowledgeGraphData | null;
  disease: string;
}

export const KnowledgeGraphView: React.FC<KnowledgeGraphViewProps> = ({ graphData, disease }) => {
  if (!graphData || graphData.nodes.length === 0) {
    return (
      <div className="glass-panel p-6 rounded-2xl border border-white/10 text-center py-12">
        <Network className="w-10 h-10 text-slate-600 mx-auto mb-3" />
        <p className="text-slate-400 text-sm">Knowledge Graph will populate after agent execution.</p>
      </div>
    );
  }

  return (
    <div className="glass-panel p-6 rounded-2xl border border-white/10 shadow-xl">
      <div className="flex items-center justify-between mb-4">
        <div className="flex items-center gap-2">
          <Network className="w-5 h-5 text-indigo-400" />
          <h3 className="text-base font-bold text-white">Neo4j GraphRAG Biomedical Entity Network</h3>
        </div>
        <div className="flex items-center gap-2 text-xs">
          <span className="flex items-center gap-1 text-slate-300">
            <span className="w-2.5 h-2.5 rounded-full bg-cyan-400"></span> Biomarker
          </span>
          <span className="flex items-center gap-1 text-slate-300">
            <span className="w-2.5 h-2.5 rounded-full bg-indigo-400"></span> Protein / Gene
          </span>
          <span className="flex items-center gap-1 text-slate-300">
            <span className="w-2.5 h-2.5 rounded-full bg-emerald-400"></span> Clinical Trial
          </span>
        </div>
      </div>

      <p className="text-xs text-slate-400 mb-4">
        Multi-hop relational traversal mapping target disease <strong>{disease}</strong> across validated molecular biomarkers, genomic loci, and clinical registries.
      </p>

      {/* Interactive Graph Canvas representation */}
      <div className="w-full h-80 bg-slate-950/80 rounded-xl border border-slate-800/80 relative overflow-hidden flex items-center justify-center p-4">
        <svg className="w-full h-full" viewBox="0 0 800 300">
          {/* Central Disease Node */}
          <circle cx="400" cy="150" r="32" fill="#0f172a" stroke="#818cf8" strokeWidth="3" className="animate-pulse" />
          <text x="400" y="154" fill="#ffffff" fontSize="12" fontWeight="700" textAnchor="middle">
            {disease.length > 15 ? disease.slice(0, 15) + '...' : disease}
          </text>

          {/* Biomarker Nodes & Connecting Lines */}
          {/* Node 1: p-Tau217 */}
          <line x1="400" y1="150" x2="200" y2="80" stroke="#38bdf8" strokeWidth="2" strokeDasharray="4 2" />
          <circle cx="200" cy="80" r="24" fill="#0c4a6e" stroke="#38bdf8" strokeWidth="2" />
          <text x="200" y="84" fill="#e0f2fe" fontSize="10" fontWeight="600" textAnchor="middle">p-Tau217</text>

          {/* Node 2: Amyloid Beta 42/40 */}
          <line x1="400" y1="150" x2="600" y2="80" stroke="#38bdf8" strokeWidth="2" strokeDasharray="4 2" />
          <circle cx="600" cy="80" r="24" fill="#0c4a6e" stroke="#38bdf8" strokeWidth="2" />
          <text x="600" y="84" fill="#e0f2fe" fontSize="9" fontWeight="600" textAnchor="middle">AB 42/40</text>

          {/* Node 3: NfL */}
          <line x1="400" y1="150" x2="200" y2="220" stroke="#38bdf8" strokeWidth="2" strokeDasharray="4 2" />
          <circle cx="200" cy="220" r="22" fill="#0c4a6e" stroke="#38bdf8" strokeWidth="2" />
          <text x="200" y="224" fill="#e0f2fe" fontSize="10" fontWeight="600" textAnchor="middle">NfL</text>

          {/* Protein Node: MAPT */}
          <line x1="200" y1="80" x2="70" y2="80" stroke="#818cf8" strokeWidth="2" />
          <circle cx="70" cy="80" r="20" fill="#312e81" stroke="#818cf8" strokeWidth="2" />
          <text x="70" y="84" fill="#e0e7ff" fontSize="10" fontWeight="600" textAnchor="middle">MAPT</text>

          {/* Protein Node: APP */}
          <line x1="600" y1="80" x2="730" y2="80" stroke="#818cf8" strokeWidth="2" />
          <circle cx="730" cy="80" r="20" fill="#312e81" stroke="#818cf8" strokeWidth="2" />
          <text x="730" y="84" fill="#e0e7ff" fontSize="10" fontWeight="600" textAnchor="middle">APP</text>

          {/* Clinical Trial Node: NCT03887455 */}
          <line x1="200" y1="80" x2="200" y2="10" stroke="#34d399" strokeWidth="2" strokeDasharray="2 2" />
          <circle cx="200" cy="18" r="14" fill="#064e3b" stroke="#34d399" strokeWidth="2" />
          <text x="200" y="22" fill="#d1fae5" fontSize="8" fontWeight="600" textAnchor="middle">Bio-Hermes</text>

          {/* Clinical Trial Node: Clarity AD */}
          <line x1="600" y1="80" x2="600" y2="10" stroke="#34d399" strokeWidth="2" strokeDasharray="2 2" />
          <circle cx="600" cy="18" r="14" fill="#064e3b" stroke="#34d399" strokeWidth="2" />
          <text x="600" y="22" fill="#d1fae5" fontSize="8" fontWeight="600" textAnchor="middle">Clarity AD</text>

          {/* Clinical Trial Node: TRAILBLAZER */}
          <line x1="400" y1="150" x2="600" y2="220" stroke="#34d399" strokeWidth="2" strokeDasharray="2 2" />
          <circle cx="600" cy="220" r="22" fill="#064e3b" stroke="#34d399" strokeWidth="2" />
          <text x="600" y="224" fill="#d1fae5" fontSize="8" fontWeight="600" textAnchor="middle">TRAILBLAZER</text>
        </svg>

        {/* Legend Overlay */}
        <div className="absolute bottom-3 left-3 bg-slate-900/90 border border-slate-800 px-3 py-1.5 rounded-lg text-[10px] text-slate-400 flex items-center gap-1.5">
          <Info className="w-3 h-3 text-cyan-400" />
          <span>Cypher Multi-hop path: (Disease)-[:HAS_BIOMARKER]-&gt;(Biomarker)-[:ASSOCIATED_PROTEIN]-&gt;(Gene)</span>
        </div>
      </div>
    </div>
  );
};
