import { CheckCircle2, Clock3, PencilLine } from "lucide-react";

import type { OutreachDraft } from "@/types";

export function OutreachDraftCard({ draft }: { draft: OutreachDraft }) {
  return (
    <div className="glass rounded-[28px] border p-6 shadow-soft">
      <div className="flex items-start justify-between gap-4">
        <div>
          <div className="font-display text-2xl font-semibold capitalize">
            {draft.draft_type.replaceAll("_", " ")}
          </div>
          <div className="mt-1 text-sm text-[rgb(var(--muted))]">{draft.style} style</div>
        </div>
        <div className="rounded-full border px-3 py-1 text-xs font-medium">
          {draft.status}
        </div>
      </div>

      <div className="mt-5 rounded-2xl border bg-white/60 p-4 text-sm leading-7 dark:bg-ink-900/60">
        {draft.content}
      </div>

      <div className="mt-5 rounded-2xl border p-4">
        <div className="text-xs uppercase tracking-[0.2em] text-[rgb(var(--muted))]">Why this draft</div>
        <div className="mt-2 text-sm">{draft.rationale}</div>
      </div>

      <div className="mt-5 flex items-center justify-between text-sm text-[rgb(var(--muted))]">
        <div className="flex items-center gap-2">
          <Clock3 className="h-4 w-4" />
          Manual send required
        </div>
        <div className="flex items-center gap-4">
          <button type="button" className="inline-flex items-center gap-2 font-medium text-ink-700 dark:text-ink-100">
            <PencilLine className="h-4 w-4" />
            Edit
          </button>
          <button type="button" className="inline-flex items-center gap-2 font-medium text-accent-700 dark:text-accent-300">
            <CheckCircle2 className="h-4 w-4" />
            Approve
          </button>
        </div>
      </div>
    </div>
  );
}

