import type { Lead } from "@/types";

const stages = [
  "discovered",
  "contacted",
  "replied",
  "meeting_booked",
  "proposal_sent",
  "closed",
] as const;

export function PipelineBoard({ leads }: { leads: Lead[] }) {
  return (
    <div className="grid gap-4 xl:grid-cols-6">
      {stages.map((stage) => {
        const items = leads.filter((lead) => lead.stage === stage);
        return (
          <div key={stage} className="glass rounded-[28px] border p-4 shadow-soft">
            <div className="mb-4 flex items-center justify-between">
              <div className="font-display text-lg font-semibold capitalize">
                {stage.replaceAll("_", " ")}
              </div>
              <span className="rounded-full bg-ink-100 px-2.5 py-1 text-xs dark:bg-ink-800">
                {items.length}
              </span>
            </div>
            <div className="space-y-3">
              {items.map((lead) => (
                <div key={lead.id} className="rounded-2xl border p-4">
                  <div className="font-medium">{lead.full_name}</div>
                  <div className="mt-1 text-sm text-[rgb(var(--muted))]">{lead.company_name}</div>
                  <div className="mt-3 text-xs text-[rgb(var(--muted))]">
                    {Math.round(lead.lead_score * 100)} score
                  </div>
                </div>
              ))}
            </div>
          </div>
        );
      })}
    </div>
  );
}

