import { ArrowRight, Lightbulb } from "lucide-react";

import type { Recommendation } from "@/types";

export function RecommendationCard({ recommendation }: { recommendation: Recommendation }) {
  return (
    <div className="rounded-2xl border p-4">
      <div className="flex items-start justify-between gap-3">
        <div>
          <div className="font-medium">
            {recommendation.lead_name} <span className="text-[rgb(var(--muted))]">at {recommendation.company_name}</span>
          </div>
          <div className="mt-1 text-xs uppercase tracking-[0.22em] text-[rgb(var(--muted))]">
            {recommendation.priority} priority
          </div>
        </div>
        <Lightbulb className="h-4 w-4 text-glow" />
      </div>
      <div className="mt-3 text-sm">
        <span className="font-medium">Pitch:</span> {recommendation.best_service}
      </div>
      <div className="mt-2 text-sm text-[rgb(var(--muted))]">{recommendation.why_now}</div>
      <div className="mt-4 inline-flex items-center gap-2 text-sm font-medium text-accent-700 dark:text-accent-300">
        {recommendation.next_action}
        <ArrowRight className="h-4 w-4" />
      </div>
    </div>
  );
}

