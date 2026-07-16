from pydantic import BaseModel

class MessageRequest(BaseModel):
    message: str
    config_id: str | None = None
    username: str | None = None
    user_id: str | None = None
