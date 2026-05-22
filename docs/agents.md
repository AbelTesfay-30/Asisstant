# Agent System

## Lead Discovery Agent

- Input: curated profile links, CSV rows, public company/job signals, user research notes
- Output: pain points, buying signals, summary
- Constraint: no aggressive scraping, no autonomous browser farming

## Portfolio Matching Agent

- Input: lead profile + service catalog
- Output: ranked services and rationale
- Logic: ICP alignment + pain point overlap + decision-maker context

## Lead Scoring Agent

- Dimensions:
  - budget probability
  - hiring intent
  - growth signal
  - engagement activity
  - technical fit
  - urgency

## Outreach Generation Agent

- Uses retrieved learning memory and lead context
- Produces:
  - connection request
  - follow-up
  - value proposition note
  - call booking message

## CRM Memory Agent

- Persists normalized lead memory to vector store
- Supports retrieval of similar past outcomes and messaging patterns

## Follow-Up Agent

- Calculates safe follow-up windows
- Suggests low-pressure next actions
- Prevents overly tight outreach cadence

## Learning Agent

- Captures outcomes after reply, meeting, proposal, or close
- Writes patterns back into vector memory for later retrieval

