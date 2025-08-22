FROM python:3.12-slim AS base

WORKDIR /app

# System deps for psycopg
RUN apt-get update && apt-get install -y build-essential libpq-dev && rm -rf /var/lib/apt/lists/*

COPY backend/pyproject.toml backend/uv.lock* /app/
RUN pip install --no-cache-dir uv &&     (test -f uv.lock && uv pip install --system -r uv.lock || true) &&     uv pip install --system -e .

COPY backend /app

# Python can import from /app
ENV PYTHONPATH=/app

# Test stage
FROM base AS test
RUN pytest -v --maxfail=1 --disable-warnings

# Production image
FROM test AS prod
RUN chmod +x /app/start.sh

EXPOSE 8000