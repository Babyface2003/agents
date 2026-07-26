import asyncio
from core.base_agent import BaseAgent


class ParserAgent(BaseAgent):
    async def process_message(self, message):
        if message.action == "parse_url":
            url = message.payload.get("url")
            print(f"[{self.agent_name}] Сбор данных с {url}...")

            parsed_text = f"Данные, полученные с сайта {url}"

            await self.send_message(
                target="rag_agent",
                action="index_text",
                payload={"text": parsed_text},
                trace_id=message.trace_id
            )


if __name__ == "__main__":
    agent = ParserAgent("parser_agent")
    asyncio.run(agent.start())