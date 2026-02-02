from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    MODEL_NAME: str = "openai/whisper-small"
    DEVICE: str = "cpu"   # force CPU only

settings = Settings()
