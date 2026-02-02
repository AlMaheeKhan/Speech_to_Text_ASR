import shutil
import tempfile
from fastapi import APIRouter, UploadFile, File
from app.services.asr_service import asr_service

router = APIRouter()

@router.post("/transcribe")
async def transcribe_audio(file: UploadFile = File(...)):
    with tempfile.NamedTemporaryFile(delete=False) as temp:
        shutil.copyfileobj(file.file, temp)
        temp_path = temp.name

    text = asr_service.transcribe(temp_path)

    return {
        "transcription": text
    }
