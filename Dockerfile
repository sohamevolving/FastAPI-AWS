# ── Stage 1: base image ───────────────────────────────────────────────────────
FROM python:3.12-slim AS base

# Don't write .pyc files; don't buffer stdout/stderr
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

WORKDIR /app

# ── Stage 2: dependencies ──────────────────────────────────────────────────────
FROM base AS deps

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

# ── Stage 3: final image ───────────────────────────────────────────────────────
FROM deps AS final

COPY main.py .

# Expose the default Uvicorn port
EXPOSE 8000

# Run the app (reload disabled in production)
CMD ["uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000"]