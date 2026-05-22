# LinkedIn Client Acquisition Assistant

Production-oriented monorepo for an ethical, AI-assisted business development platform. The system helps an AI/software consultancy discover leads, match services, generate consultative outreach drafts, track pipeline activity, and learn from outcomes without acting like a spam bot.

## Principles

- Human-in-the-loop for every outbound action
- No aggressive scraping or bulk unsolicited automation
- Organic pacing, approval workflows, and auditable actions
- Personalized, context-aware lead research and messaging
- Modular multi-agent architecture with explicit safety controls

## Stack

- Frontend: Next.js 15, TypeScript, TailwindCSS
- Backend: FastAPI, LangGraph, LangChain adapters, PostgreSQL, Redis, Chroma/Pinecone abstraction
- Auth: Clerk on the web app, JWT verification on the API
- Infra: Docker Compose for local development, Vercel + Railway/Render deployment targets

## Monorepo Layout

```text
apps/
  api/        FastAPI service, AI agents, orchestration, database, RAG
  web/        Next.js dashboard and operator workflows
docs/         Architecture and operational guidance
infra/        Deployment templates and environment examples
```

## Core Workflows

1. Leads are ingested from compliant sources such as curated LinkedIn URLs, CSV imports, CRM syncs, public company/job signals, and manually reviewed discovery sessions.
2. The discovery agent normalizes and enriches candidate leads.
3. Matching and scoring agents map signals to your service catalog and rank opportunity quality.
4. Outreach drafts are generated with RAG-backed personalization and a mandatory approval state.
5. CRM memory records stages, interactions, summaries, follow-up schedules, and conversion signals.
6. The learning agent updates heuristics and recommendations based on closed-loop outcomes.

## Safety Model

- `message_mode = "draft_only"` by default
- Approval required before any message is copied/exported for manual send
- Per-user rate limits, audit logs, and risk flags for unsafe cadence
- Discovery connectors are designed for user-provided or compliant data sources

## Local Development

1. Copy `infra/env/.env.example` to `.env` and fill values.
2. Start local services:

```bash
docker compose up --build
```

3. Frontend: `http://localhost:3000`
4. Backend: `http://localhost:8000`

## What Is Implemented

- Production-style backend service layout
- Lead, outreach, CRM, analytics, and recommendation APIs
- Multi-agent orchestration with LangGraph
- Vector-memory abstraction for Chroma or Pinecone
- Modern operator dashboard with lead feed, outreach center, CRM pipeline, analytics, and AI recommendations
- Dockerized local stack and deployment guidance

## What Still Needs Real Credentials

- Clerk project keys
- OpenAI and Anthropic API keys
- PostgreSQL, Redis, and vector store credentials
- Optional enrichment/provider credentials for compliant lead sourcing

