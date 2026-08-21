from pydantic_settings import BaseSettings, SettingsConfigDict

#settings.developer_name will give my name!
class Settings(BaseSettings):
    app_name: str = "Enterprise Agentic AI Platform"
    app_version: str = "0.1.0"
    app_env: str = "development"
    debug: bool = True
    developer_name: str = "Prarthana Sewmini Ganegama"

    model_config = SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        case_sensitive=False,
    )



settings = Settings()