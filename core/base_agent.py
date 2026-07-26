import os
import json
import asyncio
import uuid

import aio_pika
from core.protocol import AgentMessage


class BaseAgent:
    def __init__(self, agent_name: str):
        self.agent_name = agent_name
        self.amqp_url = os.getenv("RABBITMQ_URL", "amqp://guest:guest@rabbitmq:5672/")

    async def start(self):
        connection = await aio_pika.connect_robust(self.amqp_url)
        channel = await connection.channel()

        self.exchange = await channel.declare_exchange("agent_bus", aio_pika.ExchangeType.TOPIC)

        queue = await channel.declare_queue(self.agent_name, auto_delete=False)
        await queue.bind(self.exchange, routing_key=f"agent.{self.agent_name}")

        print(f"[{self.agent_name}] Агент запущен и ожидает сообщений...")

        async with queue.iterator() as queue_iter:
            async for message in queue_iter:
                async with message.process():
                    data = json.loads(message.body.decode())
                    msg = AgentMessage(**data)
                    await self.process_message(msg)

    async def send_message(self, target: str, action: str, payload: dict, trace_id: str = None):
        msg = AgentMessage(
            trace_id=trace_id or str(uuid.uuid4()),
            sender=self.agent_name,
            target=target,
            action=action,
            payload=payload
        )
        await self.exchange.publish(
            aio_pika.Message(body=json.dumps(msg.model_dump()).encode()),
            routing_key=f"agent.{target}"
        )

    async def process_message(self, message: AgentMessage):
        raise NotImplementedError