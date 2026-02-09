from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    APP_NAME: str = "Perpustakaan API"
    VERSION: str = "0.0.1"
    
    model_config = SettingsConfigDict(
        env_file=".env",
    )
    
settings = Settings()
    