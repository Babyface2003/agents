FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY core/ ./core/
COPY agents/executor_agent/ ./agents/executor_agent/

ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app

CMD ["python", "agents/executor_agent/main.py"]