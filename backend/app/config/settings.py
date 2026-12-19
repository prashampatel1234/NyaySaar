from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List


class Settings(BaseSettings):

    GROQ_API_KEY: str
    GROQ_MODEL: str = "openai/gpt-oss-20b"

    HF_MODEL_NAME: str = "intfloat/multilingual-e5-small"

    PINECONE_API_KEY: str
    PINECONE_ENV: str = ""
    PINECONE_INDEX_NAME: str

    AWS_ACCESS_KEY_ID: str = ""
    AWS_SECRET_ACCESS_KEY: str = ""
    AWS_REGION: str = ""
    S3_BUCKET_NAME: str = ""

    APP_ENV: str = "development"
    PORT: int = 8000

    SECRET_KEY: str = ""
    ALLOWED_ORIGINS: str = "http://localhost:5173"

    MEMORY_TOP_K: int = 5
    CHUNK_SIZE: int = 500
    CHUNK_OVERLAP: int = 50

    DATABASE_URL: str

    JWT_SECRET_KEY: str
    JWT_ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 30

    @property
    def allowed_origins_list(self) -> List[str]:
        return [origin.strip() for origin in self.ALLOWED_ORIGINS.split(",") if origin.strip()]

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()