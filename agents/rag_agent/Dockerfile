FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY core/ ./core/
COPY agents/rag_agent/ ./agents/rag_agent/

ENV PYTHONUNBUFFERED=1
ENV PYTHONPATH=/app

CMD ["python", "agents/rag_agent/main.py"]