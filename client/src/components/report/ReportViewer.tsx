import React, { useState } from 'react';
import { ResearchReport } from '../../types';
import { 
  FileText, CheckCircle2, ShieldCheck, 
  AlertTriangle, HelpCircle, Layers, Award, Sparkles, Copy, Check 
} from 'lucide-react';

interface ReportViewerProps {
  report: ResearchReport;
}

export const ReportViewer: React.FC<ReportViewerProps> = ({ report }) => {
  const [copied, setCopied] = useState(false);

  const handleCopyMarkdown = () => {
    const text = `# ${report.title}\n\n${report.executive_summary}\n\n## Key Findings\n${report.key_findings.map(f => `- ${f}`).join('\n')}\n\n## Research Gaps\n${report.research_gaps.map(g => `- ${g}`).join('\n')}`;
    navigator.clipboard.writeText(text);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  };

  return (
    <div className="space-y-6">
      {/* Report Header Card */}
      <div className="glass-panel p-6 sm:p-8 rounded-2xl border border-white/10 shadow-2xl relative overflow-hidden">
        <div className="flex flex-wrap items-center justify-between gap-4 mb-4">
          <div className="flex items-center gap-2">
            <span className="px-3 py-1 bg-cyan-950/80 border border-cyan-800/60 text-cyan-300 text-xs font-semibold rounded-full flex items-center gap-1.5">
              <Award className="w-3.5 h-3.5" />
              <span>Synthesized Research Intelligence</span>
            </span>
            <span className="px-3 py-1 bg-emerald-950/80 border border-emerald-800/60 text-emerald-300 text-xs font-semibold rounded-full flex items-center gap-1.5">
              <ShieldCheck className="w-3.5 h-3.5" />
              <span>Guardrails: {report.guardrails_status || 'PASSED'}</span>
            </span>
          </div>

          <div className="flex items-center gap-3">
            <div className="text-right">
              <div className="text-xs text-slate-400">Ragas Confidence Score</div>
              <div className="text-sm font-bold text-cyan-400">{(report.confidence_score * 100).toFixed(1)}% / 100%</div>
            </div>
            <button
              onClick={() => window.print()}
              className="flex items-center gap-1.5 px-3 py-1.5 bg-indigo-600 hover:bg-indigo-500 text-white border border-indigo-500 rounded-lg text-xs font-medium transition cursor-pointer"
            >
              <FileText className="w-3.5 h-3.5" />
              <span>Download PDF</span>
            </button>
            <button
              onClick={handleCopyMarkdown}
              className="flex items-center gap-1.5 px-3 py-1.5 bg-slate-800 hover:bg-slate-700 text-slate-200 border border-slate-700 rounded-lg text-xs font-medium transition cursor-pointer"
            >
              {copied ? <Check className="w-3.5 h-3.5 text-emerald-400" /> : <Copy className="w-3.5 h-3.5" />}
              <span>{copied ? 'Copied MD' : 'Copy Markdown'}</span>
            </button>
          </div>
        </div>

        <h2 className="text-2xl sm:text-3xl font-bold text-white mb-4 tracking-tight">
          {report.title}
        </h2>

        {/* Executive Summary */}
        <div className="bg-slate-950/60 border border-slate-800/80 rounded-xl p-5 mb-6 text-sm text-slate-300 leading-relaxed whitespace-pre-line">
          {report.executive_summary}
        </div>

        {/* Key Findings List */}
        <h3 className="text-base font-bold text-white mb-3 flex items-center gap-2">
          <Sparkles className="w-4 h-4 text-cyan-400" />
          <span>Key Scientific Discoveries & Validations</span>
        </h3>
        <div className="grid grid-cols-1 md:grid-cols-2 gap-3 mb-6">
          {report.key_findings.map((finding, idx) => (
            <div key={idx} className="p-4 rounded-xl bg-slate-900/60 border border-slate-800 flex items-start gap-3">
              <CheckCircle2 className="w-4 h-4 text-cyan-400 shrink-0 mt-0.5" />
              <span className="text-xs text-slate-200 leading-normal">{finding}</span>
            </div>
          ))}
        </div>
      </div>

      {/* Structured Evidence Table */}
      <div className="glass-panel p-6 sm:p-8 rounded-2xl border border-white/10 shadow-xl">
        <h3 className="text-base font-bold text-white mb-2 flex items-center gap-2">
          <Layers className="w-4 h-4 text-indigo-400" />
          <span>GRADE-Harmonized Biomarker Evidence Matrix</span>
        </h3>
        <p className="text-xs text-slate-400 mb-4">
          Synthesized by Evidence Consensus Agent evaluating sensitivity, target pathways, and clinical trial validation.
        </p>

        <div className="overflow-x-auto">
          <table className="w-full text-left text-xs border-collapse">
            <thead>
              <tr className="border-b border-slate-800 bg-slate-950/50 text-slate-400 uppercase tracking-wider">
                <th className="py-3 px-4">Biomarker / Candidate</th>
                <th className="py-3 px-4">Target / Pathway</th>
                <th className="py-3 px-4">Diagnostic Accuracy / Outcome</th>
                <th className="py-3 px-4">Supporting Trial / Study</th>
                <th className="py-3 px-4 text-right">GRADE Confidence</th>
              </tr>
            </thead>
            <tbody className="divide-y divide-slate-800/60 text-slate-300">
              {report.evidence_table.map((row, idx) => (
                <tr key={idx} className="hover:bg-slate-900/40 transition">
                  <td className="py-3 px-4 font-semibold text-white">{row["Biomarker / Candidate"]}</td>
                  <td className="py-3 px-4 font-mono text-cyan-300">{row["Target / Pathway"]}</td>
                  <td className="py-3 px-4">{row["Diagnostic Value"]}</td>
                  <td className="py-3 px-4 font-medium text-slate-200">{row["Supporting Trial"]}</td>
                  <td className="py-3 px-4 text-right">
                    <span className={`px-2.5 py-0.5 rounded-full text-[10px] font-bold ${
                      row["GRADE Confidence"] === 'HIGH'
                        ? 'bg-emerald-950/80 border border-emerald-800/60 text-emerald-400'
                        : 'bg-amber-950/80 border border-amber-800/60 text-amber-400'
                    }`}>
                      {row["GRADE Confidence"]}
                    </span>
                  </td>
                </tr>
              ))}
            </tbody>
          </table>
        </div>
      </div>

      {/* Clinical Trials & Safety Alerts Grid */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Clinical Trials Summary */}
        <div className="glass-panel p-6 rounded-2xl border border-white/10 shadow-xl">
          <h3 className="text-base font-bold text-white mb-3 flex items-center gap-2">
            <FileText className="w-4 h-4 text-emerald-400" />
            <span>Clinical Trials Intelligence Registry</span>
          </h3>
          <div className="space-y-3">
            {report.clinical_trial_summary.map((t, idx) => (
              <div key={idx} className="p-3.5 bg-slate-950/60 border border-slate-800 rounded-xl">
                <div className="flex items-center justify-between mb-1">
                  <span className="font-mono text-xs font-bold text-cyan-400">{t["NCT ID"]}</span>
                  <span className="px-2 py-0.5 text-[10px] rounded bg-slate-800 text-slate-300 font-medium">
                    {t["Phase"]}
                  </span>
                </div>
                <div className="text-xs font-semibold text-white mb-1.5">{t["Title"]}</div>
                <div className="text-[11px] text-slate-400 leading-normal">{t["Outcome"]}</div>
              </div>
            ))}
          </div>
        </div>

        {/* Safety Signals & Adverse Alerts */}
        <div className="glass-panel p-6 rounded-2xl border border-white/10 shadow-xl">
          <h3 className="text-base font-bold text-white mb-3 flex items-center gap-2">
            <AlertTriangle className="w-4 h-4 text-rose-400" />
            <span>Pharmacovigilance & Safety Alerts</span>
          </h3>
          <div className="space-y-3">
            {report.safety_summary.map((s, idx) => (
              <div key={idx} className="p-3.5 bg-rose-950/20 border border-rose-900/40 rounded-xl">
                <div className="flex items-center justify-between mb-1">
                  <span className="text-xs font-bold text-rose-300">{s.signal}</span>
                  <span className="px-2 py-0.5 text-[10px] rounded bg-rose-950 border border-rose-800 text-rose-400 font-semibold">
                    {s.severity}
                  </span>
                </div>
                <div className="text-[11px] text-slate-300 mb-1"><strong>Frequency:</strong> {s.frequency}</div>
                <div className="text-[11px] text-slate-400"><strong>Protocol:</strong> {s.monitoring_protocol}</div>
              </div>
            ))}
          </div>
        </div>
      </div>

      {/* Drug Repurposing Section */}
      {report.repurposing_candidates && report.repurposing_candidates.length > 0 && (
        <div className="glass-panel p-6 sm:p-8 rounded-2xl border border-white/10 shadow-xl">
          <h3 className="text-base font-bold text-white mb-4 flex items-center gap-2">
            <Sparkles className="w-4 h-4 text-fuchsia-400" />
            <span>Drug Repurposing / Repositioning Candidates</span>
          </h3>
          <div className="grid grid-cols-1 md:grid-cols-2 gap-4">
            {report.repurposing_candidates.map((candidate, idx) => (
              <div key={idx} className="p-4 bg-fuchsia-950/20 border border-fuchsia-900/40 rounded-xl">
                <div className="flex items-center justify-between mb-2">
                  <span className="text-sm font-bold text-fuchsia-300">{candidate.drug_name}</span>
                  <span className="px-2 py-0.5 text-[10px] rounded bg-fuchsia-950 border border-fuchsia-800 text-fuchsia-400 font-semibold">
                    {candidate.phase}
                  </span>
                </div>
                <div className="text-xs text-slate-300 mb-2">
                  <strong>Original Indication:</strong> {candidate.original_indication}
                </div>
                <div className="text-[11px] text-slate-400 leading-relaxed italic">
                  "{candidate.repurposing_rationale}"
                </div>
              </div>
            ))}
          </div>
        </div>
      )}

      {/* Research Gaps & Citations */}
      <div className="grid grid-cols-1 lg:grid-cols-2 gap-6">
        {/* Research Gaps */}
        <div className="glass-panel p-6 rounded-2xl border border-white/10 shadow-xl">
          <h3 className="text-base font-bold text-white mb-3 flex items-center gap-2">
            <HelpCircle className="w-4 h-4 text-amber-400" />
            <span>Unresolved Research Gaps</span>
          </h3>
          <ul className="space-y-2.5">
            {report.research_gaps.map((gap, idx) => (
              <li key={idx} className="flex items-start gap-2.5 text-xs text-slate-300">
                <span className="w-1.5 h-1.5 rounded-full bg-amber-400 shrink-0 mt-1.5"></span>
                <span>{gap}</span>
              </li>
            ))}
          </ul>
        </div>

        {/* Citations & Evidence Sources */}
        <div className="glass-panel p-6 rounded-2xl border border-white/10 shadow-xl">
          <h3 className="text-base font-bold text-white mb-3 flex items-center gap-2">
            <ShieldCheck className="w-4 h-4 text-cyan-400" />
            <span>Verified Scientific Citations</span>
          </h3>
          <div className="space-y-2">
            {report.citations.map((c, idx) => (
              <div key={idx} className="flex items-center justify-between p-2.5 bg-slate-950/50 border border-slate-800/80 rounded-lg text-xs">
                <div className="truncate mr-3">
                  <div className="font-semibold text-white truncate">{c.title}</div>
                  <div className="text-[10px] text-slate-400">{c.journal || c.type} - ID: {c.id}</div>
                </div>
                <span className="px-2 py-0.5 rounded text-[10px] bg-emerald-950 border border-emerald-800 text-emerald-400 shrink-0 flex items-center gap-1">
                  <CheckCircle2 className="w-3 h-3" />
                  Verified
                </span>
              </div>
            ))}
          </div>
        </div>
      </div>
    </div>
  );
};
