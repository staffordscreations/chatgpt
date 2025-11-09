FROM python:3.11-slim

WORKDIR /app
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt
COPY app ./app
ENV PYTHONPATH=/app
ENV DATABASE_URL=postgresql+psycopg2://postgres:postgres@db:5432/civic_data
CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8000"]
