from langchain.tools import tool
from langchain_core.messages import HumanMessage

from app.ai.sub_agents.sub_agents import budgeting_assistant_sub_agent


@tool
async def budgeting_assistant_agent(user_input: str, user_id: str):
    """ 
        Budgeting assistant agent that helps users allocate their money to budget it to categories, 
        the allocation should also based on the user's income and lifestyle. 
        The user will provide you with their income and lifestyle information, 
        and it will help them allocate their money to different categories.
        Asking follow-up questions to the user about their lifestyle and spending habits is important to 
        understand their financial situation and goals.

        Args:
            user_input (str): The user's message describing their income, lifestyle, and budgeting needs.
            user_id (str): The ID of the user for whom to set the budget.
    """

    message = HumanMessage(content=f"user_id {user_id}: {user_input}")
    response = await budgeting_assistant_sub_agent.ainvoke({"messages": [message]})
    return response
