from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    model_config = SettingsConfigDict(env_file=".env")
    discord_token: str
    db_path: str = "data/bot.sqlite"


settings = Settings()
