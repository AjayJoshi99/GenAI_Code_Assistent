from pydantic_settings import BaseSettings
from dotenv import load_dotenv

class Settings(BaseSettings):
    HF_TOKEN: str
    GROQ_API_KEY: str

    class Config:
        env_file = ".env"

settings = Settings()