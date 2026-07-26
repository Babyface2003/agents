FROM python:3.11-slim

WORKDIR /app

RUN pip install --no-cache-dir aio-pika pydantic

COPY core/ /app/core/
COPY agents/parser_agent/ /app/agents/parser_agent/

ENV PYTHONUNBUFFERED=1
CMD ["python", "-m", "agents.parser_agent.main"]