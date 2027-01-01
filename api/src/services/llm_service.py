from src.llm.prompts import Prompts
from src.llm.client import get_llm
from langchain_core.output_parsers import StrOutputParser


class LLMService:
    """LLMService class to handle interactions with the LLM model."""
    def __init__(self):
        self._llm = get_llm()
        self._parser = StrOutputParser()

    def ask(self, question: str) -> str:
        chain = Prompts.SYSTEM_INITIAL.to_chat_template() | self._llm | self._parser
        return chain.invoke({
            "question": question,
        })
