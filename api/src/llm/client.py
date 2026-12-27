from functools import lru_cache 

from langchain_ollama import ChatOllama


@lru_cache 
def get_llm() -> ChatOllama:
    return ChatOllama(
        model=settings.ollama_model 
        base_url=settings.ollama_url,
        temperature=0.2,
        reasoning=False
    )
