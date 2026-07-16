from app.services.chat_service import ChatService
from dotenv import load_dotenv
from langchain_core.messages import HumanMessage
from langchain.agents import create_agent
import asyncpg
from app.config.database import get_pool
from fastapi import Depends
from app.http.request.chatbot_request import MessageRequest
from fastapi import APIRouter
from langchain_openai import ChatOpenAI
from uuid import uuid4

load_dotenv()
class ChatBotController:
    router = APIRouter(tags=['Chatbot'])
    chat_service = ChatService() 
    
    @router.post('/message', response_model=MessageRequest)
    async def message(
          mess: MessageRequest,
        ):

        try:
            print(mess)
            if not mess.config_id:
                mess.config_id = uuid4().hex

            response = await ChatBotController.chat_service.chat(mess.message, mess.config_id, mess.user_id)

            print(response)
            return({
                "message": response["messages"][-1].content,
                "config_id": mess.config_id
                })
        except Exception as e:
            return({"message": str(e)})