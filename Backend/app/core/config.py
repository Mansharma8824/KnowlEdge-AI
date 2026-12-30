from pydantic_settings import SettingsConfigDict, BaseSettings
from pathlib import Path
class Settings(BaseSettings):
    DATABASE_URL :str
    DEBUG : bool = False
    EMBEDDING_DIMENSION: int = 768
    
    model_config = SettingsConfigDict(
        env_file= Path(__file__).resolve().parents[3] /".env",
        env_file_encoding= "utf-8",
        extra= "ignore"
        
    )
    
settings = Settings()