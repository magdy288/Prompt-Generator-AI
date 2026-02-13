from langchain_ollama import ChatOllama

from core.config import settings

llm = ChatOllama(
    model=settings.OLLAMA_MODEL, 
    temperature=0.5,
    base_url=settings.OLLAMA_URL,
    )
