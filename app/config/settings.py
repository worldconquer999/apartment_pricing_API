from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    DATABASE_URL: str = "postgresql://map:123456@localhost:5432/postgres"
    
    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"

settings = Settings()