FROM python:3.11-slim AS builder
WORKDIR /app
COPY requirements-api.txt .
RUN pip install --prefix=/install --no-cache-dir -r requirements-api.txt
FROM python:3.11-slim
WORKDIR /app
COPY --from=builder /install/ /usr/local/
RUN useradd --create-home --uid 10001 appuser
COPY api ./api
COPY sentiment_app ./sentiment_app
ENV PYTHONDONTWRITEBYTECODE=1 MODEL_PATH=/models/sentiment.joblib
USER appuser
EXPOSE 8000
HEALTHCHECK --interval=10s --timeout=4s --start-period=20s --retries=5 CMD ["python","-c","import urllib.request as u; u.urlopen('http://127.0.0.1:8000/health', timeout=3)"]
CMD ["uvicorn", "api.main:app", "--host", "0.0.0.0", "--port", "8000"]
