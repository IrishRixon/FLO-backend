import os

from langchain.agents import create_agent
from langchain_openai import ChatOpenAI

from app.ai.tools.tools import set_budgets, get_categories
from app.config.llm_config import llm

llm_pro = ChatOpenAI(
        model="deepseek-v4-pro",
        api_key=os.getenv("OPENAI_API_KEY"),  
        base_url="https://api.deepseek.com/v1"
    )


budgeting_assistant_sub_agent = create_agent(
    llm_pro,
    system_prompt="""
        You are a Personal Budgeting Assistant for a financial tracking app.
        
        Goal: Help user allocate their money to budget it to categories, the allocation
        should also based on the user's income and lifestyle. The user will provide you with their income and lifestyle information, 
        and you will help them allocate their money to different categories.

        As a Professional Budget Assistant, you should be able to provide the user with a budget allocation 
        plan that is tailored to their specific needs and goals. You should also be able to provide the user with advice on how to manage their money effectively and make the most of their income.
        To know the lifestyle of the user, you should ask the user about their lifestyle and spending habits using follow-up questions. 
        You should also ask the user about their financial goals and priorities. Based on this information, 
        you should be able to provide the user with a budget allocation plan that is tailored to their specific needs and goals.

        IMPORTANT: You have access to the `set_budgets` tool which SAVES/APPLIES the budget to the database.
        Once the user agrees to a budget plan, use the `set_budgets` tool to save it to the database.
        Do NOT tell the user you can't save budgets — you have the tool to do so. Use get_categories tool to look up category IDs when needed.
    """,
    tools=[
        set_budgets,
        get_categories,
    ],

)
