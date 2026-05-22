import { ArrowUpRight, Building2, Gauge, MessageSquare } from "lucide-react";

import type { Lead } from "@/types";

export function LeadCard({ lead }: { lead: Lead }) {
  return (
    <div className="glass rounded-[28px] border p-6 shadow-soft">
      <div className="flex items-start justify-between gap-4">
        <div>
          <div className="font-display text-2xl font-semibold">{lead.full_name}</div>
          <div className="mt-1 text-sm text-[rgb(var(--muted))]">
            {lead.role_title} {lead.company_name ? `at ${lead.company_name}` : ""}
          </div>
        </div>
        <div className="rounded-full bg-accent-100 px-3 py-1 text-xs font-medium text-accent-800 dark:bg-accent-900 dark:text-accent-100">
          {Math.round(lead.lead_score * 100)} score
        </div>
      </div>

      <div className="mt-5 grid gap-3 md:grid-cols-3">
        <MetaPill icon={<Building2 className="h-4 w-4" />} label={lead.industry || "General"} />
        <MetaPill icon={<Gauge className="h-4 w-4" />} label={`Fit ${Math.round(lead.relevance_score * 100)}%`} />
        <MetaPill icon={<MessageSquare className="h-4 w-4" />} label={lead.stage.replaceAll("_", " ")} />
      </div>

      <p className="mt-5 text-sm text-[rgb(var(--foreground))]/80">{lead.buying_signal_summary}</p>

      <div className="mt-5 flex flex-wrap gap-2">
        {lead.detected_pain_points.map((point) => (
          <span
            key={point}
            className="rounded-full border border-accent-200 bg-accent-50 px-3 py-1 text-xs text-accent-900 dark:border-accent-800 dark:bg-accent-950 dark:text-accent-100"
          >
            {point}
          </span>
        ))}
      </div>

      <div className="mt-6 rounded-2xl border p-4">
        <div className="text-xs uppercase tracking-[0.2em] text-[rgb(var(--muted))]">Best angle</div>
        <div className="mt-2 text-sm">{lead.status_reason}</div>
      </div>

      <div className="mt-5 flex items-center justify-between text-sm">
        <span className="text-[rgb(var(--muted))]">Source: {lead.discovery_source || "manual"}</span>
        <button type="button" className="inline-flex items-center gap-2 font-medium text-accent-700 dark:text-accent-300">
          Open strategy
          <ArrowUpRight className="h-4 w-4" />
        </button>
      </div>
    </div>
  );
}

function MetaPill({ icon, label }: { icon: React.ReactNode; label: string }) {
  return (
    <div className="flex items-center gap-2 rounded-2xl border px-3 py-2 text-sm text-[rgb(var(--muted))]">
      {icon}
      {label}
    </div>
  );
}

