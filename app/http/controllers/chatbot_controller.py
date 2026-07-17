from fastapi.responses import StreamingResponse

from app.services.chat_service import ChatService
from dotenv import load_dotenv
from app.http.request.chatbot_request import MessageRequest
from fastapi import APIRouter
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

            async def generator():
             async for chunk in ChatBotController.chat_service.chat(
                mess.message,
                mess.config_id,
                mess.user_id
            ):
                yield chunk  # ⚠️ no buffering

            print(f"Streaming response for config_id: {mess.config_id}")
            return StreamingResponse(generator(), media_type="text/plain", headers={"X-Config-ID": mess.config_id})
        except Exception as e:
            return({"message": str(e)})
