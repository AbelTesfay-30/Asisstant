import { Bolt, CalendarClock, Compass, Sparkles } from "lucide-react";

import { LeadCard } from "@/components/lead-card";
import { RecommendationCard } from "@/components/recommendation-card";
import { StatCard } from "@/components/stat-card";
import { TrendChart } from "@/components/trend-chart";
import {
  getAnalyticsSummary,
  getLeadSummary,
  getLeads,
  getRecommendations,
  getTrends,
} from "@/lib/api";

export default async function DashboardPage() {
  const [summary, leadSummary, leads, recommendations, trends] = await Promise.all([
    getAnalyticsSummary(),
    getLeadSummary(),
    getLeads(),
    getRecommendations(),
    getTrends(),
  ]);

  return (
    <div className="space-y-8">
      <section className="grid-pattern relative overflow-hidden rounded-[32px] border border-white/20 bg-hero-mesh px-8 py-10 text-white shadow-soft">
        <div className="absolute inset-0 bg-[radial-gradient(circle_at_bottom_right,rgba(255,255,255,0.12),transparent_30%)]" />
        <div className="relative grid gap-8 lg:grid-cols-[1.5fr_1fr]">
          <div>
            <div className="mb-4 inline-flex items-center gap-2 rounded-full border border-white/20 bg-white/10 px-4 py-2 text-sm">
              <Sparkles className="h-4 w-4" />
              Ethical AI SDR for LinkedIn-led growth
            </div>
            <h1 className="font-display text-4xl font-semibold leading-tight md:text-5xl">
              Find better-fit clients, write sharper outreach, and keep the process human.
            </h1>
            <p className="mt-4 max-w-2xl text-sm text-white/75 md:text-base">
              The assistant scores opportunities, drafts tailored outreach, flags timing risk, and
              keeps every outbound action in approval-only mode.
            </p>
          </div>
          <div className="grid gap-4 rounded-[28px] border border-white/20 bg-white/10 p-6">
            <div className="text-sm uppercase tracking-[0.22em] text-white/60">Today&apos;s focus</div>
            <div className="grid gap-3">
              <div className="rounded-2xl border border-white/20 bg-black/10 p-4">
                <div className="text-xs text-white/55">Best lead window</div>
                <div className="mt-1 flex items-center gap-2 text-lg font-semibold">
                  <CalendarClock className="h-5 w-5 text-glow" />
                  2 high-priority follow-ups due
                </div>
              </div>
              <div className="rounded-2xl border border-white/20 bg-black/10 p-4">
                <div className="text-xs text-white/55">Suggested service</div>
                <div className="mt-1 flex items-center gap-2 text-lg font-semibold">
                  <Bolt className="h-5 w-5 text-accent-300" />
                  AI Recruitment Automation
                </div>
              </div>
              <div className="rounded-2xl border border-white/20 bg-black/10 p-4">
                <div className="text-xs text-white/55">Discovery posture</div>
                <div className="mt-1 flex items-center gap-2 text-lg font-semibold">
                  <Compass className="h-5 w-5 text-white" />
                  Founder-led, low-volume, high-context
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>

      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-5">
        <StatCard label="Active leads" value={summary.active_leads.toString()} accent="green" />
        <StatCard label="Response rate" value={`${summary.response_rate}%`} accent="amber" />
        <StatCard label="Booked meetings" value={summary.booked_meetings.toString()} accent="blue" />
        <StatCard label="Conversion rate" value={`${summary.conversion_rate}%`} accent="slate" />
        <StatCard label="Follow-ups queued" value={leadSummary.follow_ups.toString()} accent="green" />
      </section>

      <section className="grid gap-6 xl:grid-cols-[1.25fr_0.9fr]">
        <TrendChart title="Weekly opportunity momentum" data={trends} />
        <div className="glass rounded-[28px] border p-6 shadow-soft">
          <div className="mb-4 flex items-center justify-between">
            <div>
              <h2 className="font-display text-2xl font-semibold">AI Recommendations</h2>
              <p className="text-sm text-[rgb(var(--muted))]">
                Prioritized by fit, urgency, and safe next action.
              </p>
            </div>
          </div>
          <div className="space-y-4">
            {recommendations.map((item) => (
              <RecommendationCard key={item.lead_id} recommendation={item} />
            ))}
          </div>
        </div>
      </section>

      <section className="space-y-4">
        <div>
          <h2 className="font-display text-2xl font-semibold">Lead Feed</h2>
          <p className="text-sm text-[rgb(var(--muted))]">
            Ranked opportunities with fit analysis and messaging context.
          </p>
        </div>
        <div className="grid gap-5 xl:grid-cols-2">
          {leads.slice(0, 4).map((lead) => (
            <LeadCard key={lead.id} lead={lead} />
          ))}
        </div>
      </section>
    </div>
  );
}

