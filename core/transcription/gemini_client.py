from google import genai

from apps.api.config import get_settings


class GeminiTranscriber:
    def __init__(self) -> None:
        settings = get_settings()
        self.client = genai.Client(api_key=settings.gemini_api_key)
        self.model = settings.gemini_model

    def transcribe_audio_bytes(self, audio_bytes: bytes, mime_type: str = "audio/wav") -> str:
        response = self.client.models.generate_content(
            model=self.model,
            contents=[
                {
                    "parts": [
                        {
                            "text": "Transcribe this audio into clean Khmer script. Output only the transcript.",
                        },
                        {"inline_data": {"mime_type": mime_type, "data": audio_bytes}},
                    ]
                }
            ],
        )
        return (response.text or "").strip()
