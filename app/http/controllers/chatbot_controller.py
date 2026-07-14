from app.services.chat_service import ChatService
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
import os
from langchain.agents import create_agent
import asyncpg
from app.config.database import get_pool
from fastapi import Depends
from app.http.request.chatbot_request import MessageRequest
from fastapi import APIRouter
from langchain_openai import ChatOpenAI

load_dotenv()
class ChatBotController:
    router = APIRouter(tags=['Chatbot'])
    chat_service = ChatService()
    
    @router.post('/message')
    async def message(
          mess: MessageRequest,
          db: asyncpg.Pool = Depends(get_pool)
        ):

          print(mess)
          try:
            response = ChatBotController.chat_service.chat(mess.message)

            print(response)
            return({"message": response["messages"][-1].content})

          except Exception as e:
            return({"message": str(e)})




    
    