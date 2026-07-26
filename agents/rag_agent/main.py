import asyncio
import os
from core.base_agent import BaseAgent

from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_community.vectorstores import Qdrant
from langchain_huggingface import HuggingFaceEmbeddings
from qdrant_client import QdrantClient


class RAGAgent(BaseAgent):
    def __init__(self, agent_name: str):
        super().__init__(agent_name)

        self.embeddings = HuggingFaceEmbeddings(
            model_name="sentence-transformers/all-MiniLM-L6-v2"
        )

        qdrant_url = os.getenv("QDRANT_URL", "http://qdrant:6333")
        self.client = QdrantClient(url=qdrant_url)
        self.collection_name = "agent_knowledge_base"

        self.text_splitter = RecursiveCharacterTextSplitter(
            chunk_size=500,
            chunk_overlap=50
        )

    async def process_message(self, message):
        if message.action == "index_text":
            raw_text = message.payload.get("text")
            print(f"[{self.agent_name}] Начинаем индексацию через LangChain...")

            docs = self.text_splitter.create_documents([raw_text])

            vector_store = await asyncio.to_thread(
                Qdrant.from_documents,
                documents=docs,
                embedding=self.embeddings,
                url=os.getenv("QDRANT_URL", "http://qdrant:6333"),
                collection_name=self.collection_name,
                force_recreate=False
            )

            retriever = vector_store.as_retriever(search_kwargs={"k": 2})

            retrieved_docs = await asyncio.to_thread(
                retriever.invoke,
                raw_text[:100]
            )

            context = "\n".join([doc.page_content for doc in retrieved_docs])
            print(f"[{self.agent_name}] LangChain успешно проиндексировал и извлек {len(retrieved_docs)} фрагментов.")

            await self.send_message(
                target="executor_agent",
                action="execute_task",
                payload={"context": context},
                trace_id=message.trace_id
            )


if __name__ == "__main__":
    agent = RAGAgent("rag_agent")
    asyncio.run(agent.start())