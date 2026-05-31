FROM python:3.12-slim

LABEL org.opencontainers.image.title="ruscker-fastapi-demo"
LABEL org.opencontainers.image.description="Minimal FastAPI demo for the Ruscker showcase"
LABEL org.opencontainers.image.source="https://github.com/StrategicProjects/ruscker-fastapi-demo"

WORKDIR /app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY app/ /app

EXPOSE 8000

CMD ["uvicorn", "main:app", "--proxy-headers", "--forwarded-allow-ips", "*", "--host", "0.0.0.0", "--port", "8000"]
