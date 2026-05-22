import type { TrendPoint } from "@/types";

export function TrendChart({ title, data }: { title: string; data: TrendPoint[] }) {
  const max = Math.max(...data.map((item) => item.value), 1);

  return (
    <div className="glass rounded-[28px] border p-6 shadow-soft">
      <h2 className="font-display text-2xl font-semibold">{title}</h2>
      <div className="mt-8 grid h-72 grid-cols-[repeat(auto-fit,minmax(0,1fr))] items-end gap-4">
        {data.map((item) => {
          const height = `${(item.value / max) * 100}%`;
          return (
            <div key={item.label} className="flex h-full flex-col items-center justify-end gap-3">
              <div className="relative flex h-full w-full items-end justify-center rounded-[24px] bg-ink-100/65 p-3 dark:bg-ink-900/65">
                <div
                  className="w-full rounded-[18px] bg-gradient-to-t from-accent-500 via-accent-400 to-glow"
                  style={{ height }}
                />
                <div className="absolute -top-8 text-sm font-medium">{item.value}</div>
              </div>
              <div className="text-sm text-[rgb(var(--muted))]">{item.label}</div>
            </div>
          );
        })}
      </div>
    </div>
  );
}

