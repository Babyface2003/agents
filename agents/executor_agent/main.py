import asyncio
from core.base_agent import BaseAgent

class ExecutorAgent(BaseAgent):
    async def process_message(self, message):
        if message.action == "execute_task":
            context = message.payload.get("context")
            print(f"[{self.agent_name}] Финальное выполнение задачи с контекстом: {context}")

if __name__ == "__main__":
    agent = ExecutorAgent("executor_agent")
    asyncio.run(agent.start())