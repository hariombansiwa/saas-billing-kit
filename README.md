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
