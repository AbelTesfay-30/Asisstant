import { StatCard } from "@/components/stat-card";
import { TrendChart } from "@/components/trend-chart";
import { getAnalyticsSummary, getFunnel, getTrends } from "@/lib/api";

export default async function AnalyticsPage() {
  const [summary, funnel, trends] = await Promise.all([
    getAnalyticsSummary(),
    getFunnel(),
    getTrends(),
  ]);

  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-display text-3xl font-semibold">Analytics</h1>
        <p className="text-sm text-[rgb(var(--muted))]">
          Track response quality, conversion movement, and messaging performance.
        </p>
      </div>
      <section className="grid gap-4 md:grid-cols-2 xl:grid-cols-4">
        <StatCard label="Response rate" value={`${summary.response_rate}%`} accent="amber" />
        <StatCard label="Booked meetings" value={summary.booked_meetings.toString()} accent="blue" />
        <StatCard label="Conversion rate" value={`${summary.conversion_rate}%`} accent="green" />
        <StatCard label="Top style" value={summary.top_message_style} accent="slate" />
      </section>
      <section className="grid gap-6 xl:grid-cols-[1.15fr_0.85fr]">
        <TrendChart title="Outreach effectiveness" data={trends} />
        <div className="glass rounded-[28px] border p-6 shadow-soft">
          <h2 className="font-display text-2xl font-semibold">Funnel Breakdown</h2>
          <div className="mt-5 space-y-4">
            {funnel.map((item) => (
              <div key={item.stage} className="rounded-2xl border p-4">
                <div className="flex items-center justify-between">
                  <span className="capitalize text-sm text-[rgb(var(--muted))]">
                    {item.stage.replaceAll("_", " ")}
                  </span>
                  <span className="font-display text-xl font-semibold">{item.count}</span>
                </div>
              </div>
            ))}
          </div>
        </div>
      </section>
    </div>
  );
}

