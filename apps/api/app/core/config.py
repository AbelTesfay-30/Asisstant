from functools import lru_cache

from pydantic import Field, field_validator
from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(extra="ignore", case_sensitive=False)

    app_name: str = Field(default="LinkedIn Client Acquisition Assistant", alias="APP_NAME")
    app_env: str = Field(default="development", alias="APP_ENV")
    api_prefix: str = Field(default="/api/v1", alias="API_PREFIX")
    api_host: str = Field(default="0.0.0.0", alias="API_HOST")
    api_port: int = Field(default=8000, alias="API_PORT")
    api_cors_origins: list[str] = Field(default=["http://localhost:3000"], alias="API_CORS_ORIGINS")

    postgres_url: str = Field(alias="POSTGRES_URL")
    redis_url: str = Field(alias="REDIS_URL")

    clerk_jwks_url: str = Field(default="", alias="CLERK_JWKS_URL")
    jwt_audience: str = Field(default="linked-client-acquisition", alias="JWT_AUDIENCE")
    jwt_issuer: str = Field(default="", alias="JWT_ISSUER")

    vector_store_provider: str = Field(default="chroma", alias="VECTOR_STORE_PROVIDER")
    chroma_host: str = Field(default="http://localhost:8001", alias="CHROMA_HOST")
    chroma_collection: str = Field(default="lead-memory", alias="CHROMA_COLLECTION")
    pinecone_api_key: str = Field(default="", alias="PINECONE_API_KEY")
    pinecone_index: str = Field(default="", alias="PINECONE_INDEX")

    openai_api_key: str = Field(default="", alias="OPENAI_API_KEY")
    openai_model: str = Field(default="gpt-4.1-mini", alias="OPENAI_MODEL")
    openai_embedding_model: str = Field(default="text-embedding-3-small", alias="OPENAI_EMBEDDING_MODEL")
    anthropic_api_key: str = Field(default="", alias="ANTHROPIC_API_KEY")
    anthropic_model: str = Field(default="claude-3-5-sonnet-latest", alias="ANTHROPIC_MODEL")
    default_llm_provider: str = Field(default="openai", alias="DEFAULT_LLM_PROVIDER")

    message_mode: str = Field(default="draft_only", alias="MESSAGE_MODE")
    max_daily_outreach: int = Field(default=20, alias="MAX_DAILY_OUTREACH")
    min_hours_between_touches: int = Field(default=48, alias="MIN_HOURS_BETWEEN_TOUCHES")
    safe_linkedin_actions: bool = Field(default=True, alias="SAFE_LINKEDIN_ACTIONS")

    @field_validator("api_cors_origins", mode="before")
    @classmethod
    def parse_origins(cls, value: object) -> list[str] | object:
        if isinstance(value, str):
            return [item.strip() for item in value.split(",") if item.strip()]
        return value


@lru_cache(maxsize=1)
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]
