from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_name: str = "E-Commerce API"
    debug: bool = True
    database_url: str = "postgresql+psycopg2://postgres:123@localhost:5432/ECommerce"

    model_config = SettingsConfigDict(env_file=".env")

settings = Settings()