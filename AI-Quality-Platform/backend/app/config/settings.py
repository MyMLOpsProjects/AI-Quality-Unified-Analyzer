from pydantic_settings import BaseSettings


class Settings(BaseSettings):

    APP_NAME: str = "AQUA"

    APP_VERSION: str = "1.0"

    DEBUG: bool = True

    HOST: str = "0.0.0.0"

    PORT: int = 8000

    DATABASE_URL: str

    LOG_LEVEL: str = "INFO"

    OLLAMA_MODEL: str = "llama3"

    AI_PROVIDER: str = "openai"

    OPENAI_API_KEY: str = ""

    OPENAI_MODEL: str = "gpt-5.5"

    OLLAMA_MODEL: str = "llama3"

    class Config:
        env_file = ".env"


settings = Settings()
