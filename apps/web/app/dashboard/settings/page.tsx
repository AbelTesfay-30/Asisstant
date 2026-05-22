import { ShieldCheck, Sparkles } from "lucide-react";

import { getPreferences } from "@/lib/api";

export default async function SettingsPage() {
  const preferences = await getPreferences();

  return (
    <div className="space-y-6">
      <div>
        <h1 className="font-display text-3xl font-semibold">Settings & Guardrails</h1>
        <p className="text-sm text-[rgb(var(--muted))]">
          Shape the assistant around your strongest ICP and messaging patterns.
        </p>
      </div>
      <div className="grid gap-6 xl:grid-cols-[0.9fr_1.1fr]">
        <div className="glass rounded-[28px] border p-6 shadow-soft">
          <div className="mb-5 flex items-center gap-3">
            <ShieldCheck className="h-5 w-5 text-accent-500" />
            <h2 className="font-display text-2xl font-semibold">Safety Defaults</h2>
          </div>
          <div className="space-y-3 text-sm text-[rgb(var(--muted))]">
            <p>Outbound is draft-only, never auto-sent.</p>
            <p>Human review is required before any LinkedIn action.</p>
            <p>Follow-up spacing is enforced to reduce account risk.</p>
            <p>Discovery should rely on compliant sources and curated review.</p>
          </div>
        </div>
        <div className="glass rounded-[28px] border p-6 shadow-soft">
          <div className="mb-5 flex items-center gap-3">
            <Sparkles className="h-5 w-5 text-glow" />
            <h2 className="font-display text-2xl font-semibold">Preference Memory</h2>
          </div>
          <div className="grid gap-4 md:grid-cols-2">
            <PreferenceBlock title="Preferred industries" items={preferences.preferred_industries} />
            <PreferenceBlock title="Company sizes" items={preferences.preferred_company_sizes} />
            <PreferenceBlock title="Target roles" items={preferences.target_roles} />
            <PreferenceBlock title="Message styles" items={preferences.preferred_styles} />
            <PreferenceBlock title="Winning services" items={preferences.high_converting_services} />
            <PreferenceBlock title="Rejected patterns" items={preferences.rejected_patterns} />
          </div>
        </div>
      </div>
    </div>
  );
}

function PreferenceBlock({ title, items }: { title: string; items: string[] }) {
  return (
    <div className="rounded-2xl border p-4">
      <div className="mb-3 text-sm font-medium">{title}</div>
      <div className="flex flex-wrap gap-2">
        {items.length ? (
          items.map((item) => (
            <span
              key={item}
              className="rounded-full bg-ink-100 px-3 py-1 text-xs text-ink-800 dark:bg-ink-800 dark:text-ink-100"
            >
              {item}
            </span>
          ))
        ) : (
          <span className="text-sm text-[rgb(var(--muted))]">No data yet</span>
        )}
      </div>
    </div>
  );
}

