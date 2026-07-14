from langgraph.checkpoint.memory import InMemorySaver
from langchain_core.messages import SystemMessage
from langchain_core.messages import HumanMessage
from langchain.agents import create_agent
from langchain_openai.chat_models import ChatOpenAI

import os

class ChatService:
    def __init__(self):
        self.system_prompt = """
            You are a helpful chatbot for a financial tracking app. only respond in English
        """

        self.llm = ChatOpenAI(
            model="deepseek-v4-flash",
            api_key=os.getenv("OPENAI_API_KEY"),  
            base_url="https://api.deepseek.com/v1"
        )
        self.agent = create_agent(
            self.llm,
            system_prompt=self.system_prompt,
            checkpointer=InMemorySaver()
        )

    def chat(self, message: str) -> str:

        message = HumanMessage(content=message)

        config = {"configurable": {"thread_id": "1"}}

        response = self.agent.invoke({"messages": [message]}, config)
        
        return response
    