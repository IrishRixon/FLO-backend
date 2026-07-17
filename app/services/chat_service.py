from asyncpg import Pool
from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.messages import SystemMessage
from langchain_core.messages import HumanMessage
from langchain.agents import create_agent
from langchain_openai.chat_models import ChatOpenAI

from app.ai.tools.tools import get_categories, set_budgets
from app.ai.tools.tools_agent import budgeting_assistant_agent
from app.config.llm_config import llm

class ChatService:
    def __init__(self):
        self.system_prompt = f"""
            You are a helpful chatbot for a financial tracking app.
            Only respond in English.
        """

        self.agent = create_agent(
            llm,
            system_prompt=self.system_prompt,
            tools=[get_categories, budgeting_assistant_agent, set_budgets],
            checkpointer=InMemorySaver()
        )

    async def chat(self, message: str, config_id: str, user_id: str) -> str:

        message = HumanMessage(content=f"user_id {user_id}: {message}")

        config = {"configurable": {"thread_id": config_id}}

        async for event in self.agent.astream_events({"messages": [message]}, config, version="v2"):
            if event["event"] == "on_chat_model_stream":
                chunk = event["data"]["chunk"]

                if chunk.content:
                    yield chunk.content
        
    