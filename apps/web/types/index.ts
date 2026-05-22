export type Lead = {
  id: string;
  full_name: string;
  headline: string;
  role_title: string;
  company_name: string;
  company_website?: string | null;
  linkedin_url?: string | null;
  location?: string | null;
  industry?: string | null;
  company_size?: string | null;
  activity_score: number;
  buying_signal_summary: string;
  detected_pain_points: string[];
  relevance_score: number;
  lead_score: number;
  stage: string;
  status_reason: string;
  tags: string[];
  created_at: string;
  updated_at: string;
  signals: {
    signal_type: string;
    signal_strength: number;
    description: string;
    metadata: Record<string, unknown>;
  }[];
  discovery_source?: string;
};

export type OutreachDraft = {
  id: string;
  lead_id: string;
  channel: string;
  draft_type: string;
  style: string;
  content: string;
  rationale: string;
  status: string;
  created_at: string;
};

export type Recommendation = {
  lead_id: string;
  lead_name: string;
  company_name: string;
  best_service: string;
  why_now: string;
  next_action: string;
  priority: string;
};

export type AnalyticsSummary = {
  response_rate: number;
  booked_meetings: number;
  conversion_rate: number;
  active_leads: number;
  top_message_style: string;
};

export type FunnelMetric = {
  stage: string;
  count: number;
};

export type TrendPoint = {
  label: string;
  value: number;
};

export type LeadSummary = {
  active_leads: number;
  follow_ups: number;
};

export type UserPreferences = {
  preferred_industries: string[];
  preferred_company_sizes: string[];
  target_roles: string[];
  preferred_styles: string[];
  high_converting_services: string[];
  rejected_patterns: string[];
};

