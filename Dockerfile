# ---- Stage 1: Astro build ----
FROM node:22-alpine AS web
WORKDIR /web
COPY site/package.json site/package-lock.json* ./
RUN npm install
COPY site/ ./
RUN npm run build

# ---- Stage 2: FastAPI runtime ----
FROM python:3.12-slim AS runtime
WORKDIR /app
ENV PYTHONUNBUFFERED=1 PYTHONDONTWRITEBYTECODE=1 PORT=8000
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY server/ ./server/
COPY --from=web /web/dist ./site/dist
EXPOSE 8000
CMD ["sh", "-c", "uvicorn server.main:app --host 0.0.0.0 --port ${PORT:-8000}"]
