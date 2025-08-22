# Task App — Next.js + FastAPI + Postgres (Dockerized)

## Quick Start (Local Dev)

**Prereqs:** Docker + Docker Compose

```bash
# 1) Clone this repo
# git clone <your-repo-url>
cd DragonFlyInterview

# 2) Create a `.env` file in the project root with the following variables:
POSTGRES_USER=youruser
POSTGRES_PASSWORD=yourpassword
POSTGRES_DB=yourdb
DATABASE_URL=postgresql+psycopg2://youruser:yourpassword@db:5432/yourdb
NEXT_PUBLIC_API_URL=http://localhost:8000

# 3) Boot everything
docker compose up --build
```

Open:
- Frontend: http://localhost:3000
- Backend docs: http://localhost:8000/docs
