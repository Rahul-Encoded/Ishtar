from fastapi import APIRouter
from jarvis.schemas.chat import ChatRequest, ChatResponse
from datetime import datetime, timezone
from jarvis.services.llm import generate_reply

router = APIRouter()

@router.post("/chat", response_model=ChatResponse)
async def post_chat(request: ChatRequest) -> ChatResponse:
    reply = await generate_reply(request.message) 
    return ChatResponse(
        message = reply,
        timestamp=datetime.now(timezone.utc),
    )