# API Surface

## Leads

- `GET /api/v1/leads`
- `POST /api/v1/leads`
- `POST /api/v1/leads/discover`
- `PATCH /api/v1/leads/{lead_id}/stage`
- `GET /api/v1/leads/stats/summary`

## Outreach

- `GET /api/v1/outreach`
- `POST /api/v1/outreach/generate`
- `POST /api/v1/outreach/{draft_id}/approve`

## CRM

- `GET /api/v1/crm/followups`
- `GET /api/v1/crm/leads/{lead_id}/events`
- `POST /api/v1/crm/leads/{lead_id}/events`
- `POST /api/v1/crm/feedback`

## Analytics

- `GET /api/v1/analytics/summary`
- `GET /api/v1/analytics/funnel`
- `GET /api/v1/analytics/trends`

## Settings

- `GET /api/v1/settings/preferences`
- `PUT /api/v1/settings/preferences`

