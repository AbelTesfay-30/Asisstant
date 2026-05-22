from typing import Any

from langchain_anthropic import ChatAnthropic
from langchain_openai import ChatOpenAI, OpenAIEmbeddings

from app.core.config import get_settings


settings = get_settings()


def get_chat_model(provider: str | None = None) -> Any:
    selected = provider or settings.default_llm_provider
    if selected == "anthropic" and settings.anthropic_api_key:
        return ChatAnthropic(model=settings.anthropic_model, api_key=settings.anthropic_api_key, temperature=0.2)
    return ChatOpenAI(model=settings.openai_model, api_key=settings.openai_api_key, temperature=0.2)


def get_embedding_model() -> OpenAIEmbeddings:
    return OpenAIEmbeddings(
        model=settings.openai_embedding_model,
        api_key=settings.openai_api_key,
    )

