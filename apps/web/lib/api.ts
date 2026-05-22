import type {
  AnalyticsSummary,
  FunnelMetric,
  Lead,
  LeadSummary,
  OutreachDraft,
  Recommendation,
  TrendPoint,
  UserPreferences,
} from "@/types";

const API_URL = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000/api/v1";

async function fetchJson<T>(path: string, fallback: T): Promise<T> {
  try {
    const response = await fetch(`${API_URL}${path}`, {
      cache: "no-store",
      headers: {
        "Content-Type": "application/json",
      },
    });
    if (!response.ok) {
      return fallback;
    }
    return (await response.json()) as T;
  } catch {
    return fallback;
  }
}

const sampleLeads: Lead[] = [
  {
    id: "1",
    full_name: "Maya Henson",
    headline: "Founder building HR operations software",
    role_title: "Founder",
    company_name: "TalentForge",
    company_website: "https://talentforge.example",
    linkedin_url: "",
    location: "London, UK",
    industry: "HR Tech",
    company_size: "11-50",
    activity_score: 8.2,
    buying_signal_summary: "Founder recently discussed recruiter overload and the need to speed up candidate screening.",
    detected_pain_points: ["candidate screening load", "manual workflows", "hiring scale"],
    relevance_score: 0.88,
    lead_score: 0.84,
    stage: "discovered",
    status_reason: "AI Recruitment Automation aligns because the lead shows recruiter workflow pain and founder-level urgency.",
    tags: ["hr", "founder"],
    created_at: new Date().toISOString(),
    updated_at: new Date().toISOString(),
    signals: [],
    discovery_source: "manual review"
  },
  {
    id: "2",
    full_name: "Daniel Ofori",
    headline: "CEO at a student finance startup",
    role_title: "CEO",
    company_name: "GrantLoop",
    company_website: "https://grantloop.example",
    linkedin_url: "",
    location: "Accra, Ghana",
    industry: "Education",
    company_size: "11-50",
    activity_score: 7.8,
    buying_signal_summary: "Leadership is talking publicly about helping students discover and qualify for funding faster.",
    detected_pain_points: ["application complexity", "manual eligibility review"],
    relevance_score: 0.81,
    lead_score: 0.79,
    stage: "contacted",
    status_reason: "Scholarship Matching Platforms align because the company is clearly solving student application qualification at scale.",
    tags: ["education", "students"],
    created_at: new Date().toISOString(),
    updated_at: new Date().toISOString(),
    signals: [],
    discovery_source: "curated source"
  },
  {
    id: "3",
    full_name: "Rachel Kim",
    headline: "COO at a fast-growing SaaS startup",
    role_title: "COO",
    company_name: "StackPilot",
    company_website: "https://stackpilot.example",
    linkedin_url: "",
    location: "Toronto, Canada",
    industry: "SaaS",
    company_size: "51-200",
    activity_score: 6.9,
    buying_signal_summary: "Operations leadership is sharing hiring updates and internal workflow pain as the team expands.",
    detected_pain_points: ["manual workflows", "hiring scale"],
    relevance_score: 0.76,
    lead_score: 0.74,
    stage: "replied",
    status_reason: "AI Workflow Automation aligns because the company is scaling and likely needs better internal operations leverage.",
    tags: ["saas", "operations"],
    created_at: new Date().toISOString(),
    updated_at: new Date().toISOString(),
    signals: [],
    discovery_source: "public signal"
  }
];

const sampleDrafts: OutreachDraft[] = [
  {
    id: "d1",
    lead_id: "1",
    channel: "linkedin",
    draft_type: "connection_request",
    style: "consultative",
    content:
      "Maya, I saw your note about screening volume increasing as TalentForge grows. I build AI recruitment workflows for teams that want faster shortlisting without adding more manual review. Thought it might be useful to connect and compare notes.",
    rationale:
      "Uses a visible hiring-scale signal, addresses one operational pain point, and keeps the CTA low-pressure.",
    status: "draft",
    created_at: new Date().toISOString()
  },
  {
    id: "d2",
    lead_id: "2",
    channel: "linkedin",
    draft_type: "follow_up",
    style: "solution-oriented",
    content:
      "Daniel, your work around helping students navigate funding stood out. I’ve been thinking about how AI matching could reduce manual eligibility review while improving recommendation quality. If useful, I can share a lightweight architecture approach.",
    rationale:
      "Frames the message around a student-platform workflow problem and offers practical value instead of a hard pitch.",
    status: "approved",
    created_at: new Date().toISOString()
  }
];

const sampleRecommendations: Recommendation[] = [
  {
    lead_id: "1",
    lead_name: "Maya Henson",
    company_name: "TalentForge",
    best_service: "AI Recruitment Automation",
    why_now: "Hiring volume and manual review pain are both visible in recent activity.",
    next_action: "Personalize the first sentence with her latest hiring note.",
    priority: "high"
  },
  {
    lead_id: "2",
    lead_name: "Daniel Ofori",
    company_name: "GrantLoop",
    best_service: "Scholarship Matching Platforms",
    why_now: "The business case is already centered on student qualification and matching accuracy.",
    next_action: "Offer an architecture sketch, not a sales pitch.",
    priority: "medium"
  }
];

export async function getLeads() {
  return fetchJson<Lead[]>("/leads", sampleLeads);
}

export async function getOutreachDrafts() {
  return fetchJson<OutreachDraft[]>("/outreach", sampleDrafts);
}

export async function getRecommendations() {
  return fetchJson<Recommendation[]>("/recommendations", sampleRecommendations);
}

export async function getAnalyticsSummary() {
  return fetchJson<AnalyticsSummary>("/analytics/summary", {
    response_rate: 28.4,
    booked_meetings: 6,
    conversion_rate: 9.3,
    active_leads: 24,
    top_message_style: "consultative",
  });
}

export async function getFunnel() {
  return fetchJson<FunnelMetric[]>("/analytics/funnel", [
    { stage: "discovered", count: 14 },
    { stage: "contacted", count: 6 },
    { stage: "replied", count: 3 },
    { stage: "meeting_booked", count: 1 },
    { stage: "proposal_sent", count: 0 },
    { stage: "closed", count: 0 },
  ]);
}

export async function getTrends() {
  return fetchJson<TrendPoint[]>("/analytics/trends", [
    { label: "Mon", value: 10 },
    { label: "Tue", value: 18 },
    { label: "Wed", value: 14 },
    { label: "Thu", value: 22 },
    { label: "Fri", value: 17 },
  ]);
}

export async function getLeadSummary() {
  return fetchJson<LeadSummary>("/leads/stats/summary", {
    active_leads: 24,
    follow_ups: 5,
  });
}

export async function getPreferences() {
  return fetchJson<UserPreferences>("/settings/preferences", {
    preferred_industries: ["HR Tech", "SaaS", "Education"],
    preferred_company_sizes: ["11-50", "51-200"],
    target_roles: ["Founder", "CEO", "COO", "Head of Talent"],
    preferred_styles: ["consultative", "technical advisor"],
    high_converting_services: ["AI Recruitment Automation", "AI Workflow Automation"],
    rejected_patterns: ["generic opening lines", "hard-close CTAs"],
  });
}

