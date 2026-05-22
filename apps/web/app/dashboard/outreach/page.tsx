import { OutreachDraftCard } from "@/components/outreach-draft-card";
import { getOutreachDrafts } from "@/lib/api";

export default async function OutreachPage() {
  const drafts = await getOutreachDrafts();

  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-display text-3xl font-semibold">Outreach Center</h1>
        <p className="text-sm text-[rgb(var(--muted))]">
          Every message remains a draft until approved and sent manually.
        </p>
      </div>
      <div className="grid gap-5 xl:grid-cols-2">
        {drafts.map((draft) => (
          <OutreachDraftCard key={draft.id} draft={draft} />
        ))}
      </div>
    </div>
  );
}

