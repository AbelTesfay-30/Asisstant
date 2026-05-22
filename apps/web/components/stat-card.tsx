import { cn } from "@/lib/utils";

const accents = {
  green: "from-accent-400/25 to-accent-500/5",
  amber: "from-orange-300/30 to-orange-500/5",
  blue: "from-sky-300/30 to-sky-500/5",
  slate: "from-ink-300/25 to-ink-500/5",
};

export function StatCard({
  label,
  value,
  accent,
}: {
  label: string;
  value: string;
  accent: keyof typeof accents;
}) {
  return (
    <div className={cn("rounded-[28px] border bg-gradient-to-br p-5 shadow-soft", accents[accent])}>
      <div className="text-sm text-[rgb(var(--muted))]">{label}</div>
      <div className="mt-4 font-display text-3xl font-semibold">{value}</div>
    </div>
  );
}

