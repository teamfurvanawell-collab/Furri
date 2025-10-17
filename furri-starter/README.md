
# Furri — Pet Wellness Assistant (API + DB + Widget + Website)

**Furri** is the production-ready, embeddable chatbot for ANY pet species on **FurvanaWell**.

Includes:
- FastAPI `/chat` (RAG with pgvector) + triage guardrails
- PostgreSQL + pgvector schema and seed script
- React widget built to a single IIFE file
- Static website for quick demos
- Docker Compose for local dev and easy cloud deploy (Railway + Neon + Vercel)

> **Boundary**: General wellness education and triage guidance — **not** veterinary diagnosis or prescriptions.

## Local Dev
```bash
cp .env.example .env   # add OPENAI_API_KEY
docker compose up --build -d
docker compose exec api python scripts/load_kb.py
# Site: http://localhost:8080  |  API: http://localhost:8000/healthz
```

## Production
- **DB**: Neon (Postgres + pgvector)
- **API**: Railway (`/api` Dockerfile)
- **Web**: Vercel (serve `/web`, include widget bundle)

CORS:
```
ALLOWED_ORIGINS=https://furvanawell.com,https://www.furvanawell.com
```

Embed on your site:
```html
<div id="furri-widget"></div>
<script src="/furri-widget.iife.js"
        data-api="https://api.furvanawell.com"
        data-mount-id="furri-widget"></script>
```

## API
POST `/chat`
```json
{"session_id":"abc123","message":"My turtle isn't eating","pet_profile":{"species":"turtle","age_years":5,"region":"TX-North"}}
```

## Security
- Keep the API key server-side
- Limit origins and rate
- Back up the DB; review KB content regularly

© 2025 FurvanaWell. All rights reserved.
