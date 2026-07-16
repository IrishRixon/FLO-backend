import os

from langchain_openai import ChatOpenAI


llm = ChatOpenAI(
        model="deepseek-v4-pro",
        api_key=os.getenv("OPENAI_API_KEY"),  
        base_url="https://api.deepseek.com/v1"
    )