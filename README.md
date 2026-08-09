# SaaS Billing Kit

Multi-tenant SaaS skeleton: Next.js frontend + FastAPI backend, org membership, role RBAC, and Stripe billing stubs.

## Architecture

```
web/ (Next.js)  →  api/ (FastAPI)  →  SQLite/Postgres
                         ↓
                 Stripe stubs (checkout/portal/webhooks)
```

## Quick start

### API
```bash
cd api
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt
cp ../.env.example .env
mkdir -p data
uvicorn app.main:app --reload --port 8000
```

### Web
```bash
cd web
npm install
cp ../.env.example .env.local
npm run dev
```

## Roles

- `owner` — billing + members
- `admin` — members + settings
- `member` — read product surfaces

## Tests

```bash
cd api && pytest -q
```

## Production hardening

### Fixed in this pass
- CI for API+web + fixed docker-compose (api Dockerfile under api/, web volume not nested under volumes)
- bcrypt password hashing via passlib (legacy hash still verified)
- Clearer Stripe live vs stub path; webhook signature stub documented
- E2E signup/login/orgs auth test
- Request-id middleware + /ready

### Remaining stub limits
- Stripe SDK Session.create not fully wired — live key returns live-shaped stubs
- Webhook signature verification is demo-tolerant without secret

