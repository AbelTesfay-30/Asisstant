"use client";

import Link from "next/link";
import { usePathname } from "next/navigation";
import { BarChart3, Briefcase, CircleDashed, Home, MessageSquareText, Settings2 } from "lucide-react";

import { ThemeToggle } from "@/components/theme-toggle";
import { cn } from "@/lib/utils";

const navigation = [
  { href: "/dashboard", label: "Overview", icon: Home },
  { href: "/dashboard/leads", label: "Lead Feed", icon: Briefcase },
  { href: "/dashboard/outreach", label: "Outreach", icon: MessageSquareText },
  { href: "/dashboard/pipeline", label: "Pipeline", icon: CircleDashed },
  { href: "/dashboard/analytics", label: "Analytics", icon: BarChart3 },
  { href: "/dashboard/settings", label: "Settings", icon: Settings2 },
];

export function AppShell({ children }: { children: React.ReactNode }) {
  const pathname = usePathname();

  return (
    <div className="min-h-screen">
      <div className="mx-auto grid min-h-screen max-w-[1600px] gap-6 px-4 py-4 lg:grid-cols-[280px_1fr]">
        <aside className="glass hidden rounded-[32px] border p-5 shadow-soft lg:flex lg:flex-col">
          <div className="rounded-[28px] bg-hero-mesh p-6 text-white">
            <div className="text-xs uppercase tracking-[0.28em] text-white/60">Acquisition AI</div>
            <div className="mt-3 font-display text-3xl font-semibold leading-tight">
              Relationship-led client acquisition.
            </div>
            <p className="mt-3 text-sm text-white/70">
              Multi-agent research, scoring, memory, and outreach drafting.
            </p>
          </div>
          <nav className="mt-6 space-y-2">
            {navigation.map((item) => {
              const Icon = item.icon;
              const active = pathname === item.href;
              return (
                <Link
                  key={item.href}
                  href={item.href}
                  className={cn(
                    "flex items-center gap-3 rounded-2xl px-4 py-3 text-sm transition",
                    active
                      ? "bg-ink-900 text-white dark:bg-accent-500"
                      : "text-[rgb(var(--foreground))]/70 hover:bg-ink-100 dark:hover:bg-ink-800",
                  )}
                >
                  <Icon className="h-4 w-4" />
                  {item.label}
                </Link>
              );
            })}
          </nav>
          <div className="mt-auto rounded-2xl border p-4 text-sm text-[rgb(var(--muted))]">
            Manual approval is required before any outbound message.
          </div>
        </aside>
        <main className="glass rounded-[32px] border shadow-soft">
          <header className="flex items-center justify-between border-b px-6 py-5">
            <div>
              <div className="text-xs uppercase tracking-[0.28em] text-[rgb(var(--muted))]">Operator cockpit</div>
              <div className="font-display text-2xl font-semibold">LinkedIn Client Acquisition Assistant</div>
            </div>
            <ThemeToggle />
          </header>
          <div className="border-b px-4 py-3 lg:hidden">
            <div className="flex gap-2 overflow-x-auto pb-1">
              {navigation.map((item) => {
                const active = pathname === item.href;
                return (
                  <Link
                    key={item.href}
                    href={item.href}
                    className={cn(
                      "whitespace-nowrap rounded-full border px-3 py-2 text-sm",
                      active ? "bg-ink-900 text-white dark:bg-accent-500" : "text-[rgb(var(--muted))]",
                    )}
                  >
                    {item.label}
                  </Link>
                );
              })}
            </div>
          </div>
          <div className="p-6">{children}</div>
        </main>
      </div>
    </div>
  );
}
