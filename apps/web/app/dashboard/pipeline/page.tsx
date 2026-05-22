import { PipelineBoard } from "@/components/pipeline-board";
import { getLeads } from "@/lib/api";

export default async function PipelinePage() {
  const leads = await getLeads();

  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-display text-3xl font-semibold">CRM Pipeline</h1>
        <p className="text-sm text-[rgb(var(--muted))]">
          Move relationships forward based on responses, meetings, and proposal progress.
        </p>
      </div>
      <PipelineBoard leads={leads} />
    </div>
  );
}

