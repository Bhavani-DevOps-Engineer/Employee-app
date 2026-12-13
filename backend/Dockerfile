# ---------- Stage 1: install Python packages ----------
FROM python:3.12-slim AS builder

WORKDIR /build
COPY requirements.txt .

# Longer timeout + retries for slow networks.
# The cache mount keeps downloaded packages between builds, so a retry
# (or a later rebuild) does not download everything again.
RUN --mount=type=cache,target=/root/.cache/pip \
    pip install --default-timeout=120 --retries 10 \
        --prefix=/install -r requirements.txt

# ---------- Stage 2: small runtime image ----------
FROM python:3.12-slim

# No .pyc files, logs go straight to stdout (docker logs / kubectl logs)
ENV PYTHONDONTWRITEBYTECODE=1 \
    PYTHONUNBUFFERED=1

# Run as a non-root user
RUN useradd --create-home --uid 10001 appuser

WORKDIR /app
COPY --from=builder /install /usr/local
COPY app/ ./app/
COPY wsgi.py .

USER 10001
EXPOSE 5000

# Docker marks the container unhealthy if /health stops answering
HEALTHCHECK --interval=15s --timeout=3s --start-period=10s --retries=3 \
  CMD python -c "import urllib.request; urllib.request.urlopen('http://127.0.0.1:5000/health', timeout=2)" || exit 1

CMD ["gunicorn", "--bind", "0.0.0.0:5000", "--workers", "1", "--threads", "4", "--access-logfile", "-", "wsgi:app"]
