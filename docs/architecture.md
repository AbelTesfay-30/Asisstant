# Architecture

## Topology

- `apps/web`: operator dashboard, approval workflows, analytics, settings
- `apps/api`: lead intelligence service, agent runtime, CRM memory, recommendations
- `postgres`: relational source of truth
- `redis`: caching, queues, short-term orchestration state
- `vector store`: semantic lead memory and retrieval

## Bounded Contexts

### Lead Intelligence

- lead discovery sessions
- lead enrichment
- company + profile signal extraction
- buying-signal detection

### Opportunity Management

- lead scoring
- pipeline stage transitions
- activity and follow-up tracking
- proposal/meeting outcomes

### Outreach Intelligence

- draft generation
- personalization context assembly
- style controls
- approval state tracking

### Learning and Memory

- interaction summaries
- conversion pattern extraction
- vectorized snippets
- recommendation tuning

## Compliance Envelope

- Uses compliant sources and user-provided profile URLs or exports
- Never auto-sends on LinkedIn
- Maintains risk flags, action pacing, and approval requirements
- Stores audit log entries for scoring, recommendations, and message drafts

