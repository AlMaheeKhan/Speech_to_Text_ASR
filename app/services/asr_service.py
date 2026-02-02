import torch
from transformers import WhisperProcessor, WhisperForConditionalGeneration
from app.core.config import settings
import librosa

class ASRService:
    def __init__(self):
        self.processor = WhisperProcessor.from_pretrained(settings.MODEL_NAME)
        self.model = WhisperForConditionalGeneration.from_pretrained(
            settings.MODEL_NAME
        )
        self.model.eval()

    def transcribe(self, audio_path: str) -> str:
        audio, sr = librosa.load(audio_path, sr=16000)

        inputs = self.processor(
            audio,
            sampling_rate=16000,
            return_tensors="pt"
        )

        with torch.no_grad():
            predicted_ids = self.model.generate(
                inputs.input_features,
                num_beams=5
            )

        transcription = self.processor.batch_decode(
            predicted_ids,
            skip_special_tokens=True
        )[0]

        return transcription


asr_service = ASRService()
