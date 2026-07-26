import asyncio
import json
import aio_pika

async def main():
    connection = await aio_pika.connect_robust("amqp://guest:guest@localhost:5672/")
    async with connection:
        channel = await connection.channel()
        exchange = await channel.declare_exchange("agent_bus", aio_pika.ExchangeType.TOPIC)

        message_body = {
            "trace_id": "test-trace-12345",
            "sender": "client",
            "target": "parser_agent",
            "action": "parse_url",
            "payload": {"url": "https://habr.com/ru/companies/bhv_publishing/articles/1047522/"}
        }

        await exchange.publish(
            aio_pika.Message(body=json.dumps(message_body).encode()),
            routing_key="agent.parser_agent"
        )
        print("Тестовое сообщение успешно отправлено parser_agent!")

if __name__ == "__main__":
    asyncio.run(main())