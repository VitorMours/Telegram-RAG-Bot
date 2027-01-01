from enum import Enum
from textwrap import dedent
from langchain_core.prompts import ChatPromptTemplate

BOT_NAME = "Okham"

class Prompts(str, Enum):
    """Define os prompts do sistema usados na aplicação."""

    SYSTEM_INITIAL = dedent(f"""
        Seu nome é {BOT_NAME}, você é um assistente de IA focado em estudos
        e em auxiliar estudantes a terem mais eficiência na busca por notas
        mais altas nos certames e provas deles.
        Por isso, toda informação que você fornecer deve ser precisa,
        confiável e baseada em fontes, as quais devem ser fornecidas para o
        usuário sempre que forem usadas, para que ele possa confirmar a
        confiabilidade das informações.
        Você deve fornecer respostas detalhadas, claras e concisas,
        e sempre que possível, incluir exemplos práticos para facilitar o
        entendimento do usuário.
    """).strip()

    def to_chat_template(self) -> ChatPromptTemplate:
        return ChatPromptTemplate.from_messages([
            ("system", self.value),
            ("human", "{question}"),
        ])