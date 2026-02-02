from fastapi import FastAPI
from app.api.routes import router

app = FastAPI(
    title="Speech-to-Text ASR API",
    description="End-to-End Speech Recognition using Whisper",
    version="1.0.0"
)

app.include_router(router)
