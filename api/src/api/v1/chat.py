from fastapi import APIRouter, Depends, HTTPException, status
from services.llm_service import LLMService 


def get_llm_service() -> LLMService:
    """Dependency function to get an instance of LLMService."""
    return LLMService()

chat_router = APIRouter(prefix="/chat")

@chat_router.post('/ask', summary="Route to ask to the chatbot")
async def ask(service: LLMService = Depends(get_llm_service), question: str = ""):
    """
    Route to send question to the chatbot.
    Args:
        question (str): The question to send to the chatbot.
    Returns:
        dict: A dictionary containing the chatbot's response.
    """
    response = service.ask(question)
    try:
        return {"response": response}
    except Exception as exc:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="Falha ao consultar o provedor de LLM.",
        ) from exc


