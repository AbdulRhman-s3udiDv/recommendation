from pydantic_settings import BaseSettings, SettingsConfigDict
from typing import List
from urllib.parse import quote
import json


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8", extra="ignore")

    SUPABASE_URL: str = ""
    SUPABASE_ANON_KEY: str = ""
    SUPABASE_SERVICE_ROLE_KEY: str = ""

    DATABASE_URL: str = ""
    DATABASE_PASSWORD: str = ""
    SUPABASE_REGION: str = "eu-central-1"

    @property
    def async_database_url(self) -> str:
        # Build from SUPABASE_URL + DATABASE_PASSWORD (password is auto URL-encoded)
        if self.DATABASE_PASSWORD and self.SUPABASE_URL:
            project_ref = self.SUPABASE_URL.split("//")[1].split(".")[0]
            encoded_pw = quote(self.DATABASE_PASSWORD, safe="")
            return f"postgresql+asyncpg://postgres.{project_ref}:{encoded_pw}@aws-0-{self.SUPABASE_REGION}.pooler.supabase.com:5432/postgres"

        url = self.DATABASE_URL
        if not url:
            return "sqlite+aiosqlite:///./local.db"
        for prefix in ("postgresql://", "postgresql+psycopg2://", "postgres://"):
            if url.startswith(prefix):
                return "postgresql+asyncpg://" + url[len(prefix):]
        return url
    REDIS_URL: str = "redis://localhost:6379"

    GROQ_API_KEY: str = ""

    SECRET_KEY: str = "changeme"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7

    APP_ENV: str = "development"
    BACKEND_CORS_ORIGINS: str = '["http://localhost:5173","http://localhost:3000"]'

    MODEL_DIR: str = "./ml_models"
    SVD_N_FACTORS: int = 50
    SVD_N_EPOCHS: int = 20
    NCF_EMBEDDING_DIM: int = 64
    NCF_EPOCHS: int = 30
    NCF_BATCH_SIZE: int = 256
    NCF_LEARNING_RATE: float = 0.001

    HYBRID_WEIGHT_USER_BASED: float = 0.15
    HYBRID_WEIGHT_ITEM_BASED: float = 0.15
    HYBRID_WEIGHT_SVD: float = 0.20
    HYBRID_WEIGHT_NCF: float = 0.20
    HYBRID_WEIGHT_TFIDF: float = 0.15
    HYBRID_WEIGHT_KNOWLEDGE: float = 0.15

    REC_CACHE_TTL: int = 300
    SIMILARITY_COORDS_CACHE_TTL: int = 3600

    def get_cors_origins(self) -> List[str]:
        try:
            return json.loads(self.BACKEND_CORS_ORIGINS)
        except Exception:
            return ["http://localhost:5173", "http://localhost:3000"]


settings = Settings()
