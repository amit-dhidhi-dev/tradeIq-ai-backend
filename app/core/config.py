from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "TradeIQ AI"
    VERSION: str = "1.0.0"
    API_V1_STR: str = "/api/v1"
    
    # Database
    DATABASE_URL: str = "sqlite+aiosqlite:///./tradeiq.db"
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379"
    
    # Auth
    API_SECRET_KEY: str = "your-internal-api-secret"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 60 * 24 * 8  # 8 Days
    
    # APIs
    OPENAI_API_KEY: str = ""
    OPENAI_MODEL: str = "gpt-4o-mini"
    ALPHA_VANTAGE_KEY: str = ""
    NEWSAPI_KEY: str = ""
    
    class Config:
        env_file = ".env"

settings = Settings()
