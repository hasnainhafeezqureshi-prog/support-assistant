FROM python:3.12-slim
WORKDIR /app
COPY requirements-api.txt .
RUN --mount=type=cache,target=/root/.cache/pip pip install --upgrade pip
RUN --mount=type=cache,target=/root/.cache/pip pip install --default-timeout=120 --retries 10 --resume-retries 20 -r requirements-api.txt
COPY . .
CMD ["uvicorn", "api:app", "--host", "0.0.0.0", "--port", "8000"]