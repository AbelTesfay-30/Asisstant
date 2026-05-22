import { LeadCard } from "@/components/lead-card";
import { getLeads } from "@/lib/api";

export default async function LeadsPage() {
  const leads = await getLeads();

  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-display text-3xl font-semibold">Lead Feed</h1>
        <p className="text-sm text-[rgb(var(--muted))]">
          Review fit, pain points, and recommended service positioning before outreach.
        </p>
      </div>
      <div className="grid gap-5 xl:grid-cols-2">
        {leads.map((lead) => (
          <LeadCard key={lead.id} lead={lead} />
        ))}
      </div>
    </div>
  );
}

