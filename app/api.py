from app.http.controllers.chatbot_controller import ChatBotController
from fastapi import FastAPI

def routing(app: FastAPI):
    app.include_router(
        ChatBotController.router,
        prefix="/chatbot"
    )

    return app