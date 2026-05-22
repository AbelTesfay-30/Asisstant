# Deployment

## Frontend

- Platform: Vercel
- App root: `apps/web`
- Build command: `npm run build`
- Output: Next.js default
- Required env:
  - `NEXT_PUBLIC_APP_URL`
  - `NEXT_PUBLIC_API_URL`
  - `NEXT_PUBLIC_CLERK_PUBLISHABLE_KEY`
  - `CLERK_SECRET_KEY`

## Backend

- Platform: Railway or Render
- App root: `apps/api`
- Start command: `uvicorn app.main:app --host 0.0.0.0 --port 8000`
- Health check: `/health`
- Required env:
  - `POSTGRES_URL`
  - `REDIS_URL`
  - `OPENAI_API_KEY`
  - `ANTHROPIC_API_KEY`
  - `VECTOR_STORE_PROVIDER`
  - `CHROMA_HOST` or Pinecone credentials
  - Clerk JWT settings

## Production Recommendations

1. Put PostgreSQL on a managed service with PITR enabled.
2. Use managed Redis for queue and cache durability.
3. Keep vector storage isolated from transactional data.
4. Store provider secrets in platform secret managers only.
5. Run DB migrations during deploy before app rollout.
6. Add error monitoring such as Sentry on both frontend and backend.
7. Enable WAF, rate limiting, and bot protection on public routes.

## Security Checklist

- Clerk-protected dashboard routes
- JWT verification on API
- Draft-only outbound policy
- Audit logs for lead scoring and outreach review
- Environment-only secret storage
- Explicit follow-up pacing constraints

