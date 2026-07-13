from app.http.request.chatbot_request import MessageRequest
from fastapi import APIRouter

class ChatBotController:
    router = APIRouter(tags=['Chatbot'])

    @router.post('/message')
    async def message(self, mess: MessageRequest):
        return 




    
    