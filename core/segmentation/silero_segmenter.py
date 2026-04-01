from dataclasses import dataclass


@dataclass
class SpeechSegment:
    start_sec: float
    end_sec: float


class SileroSegmenter:
    def __init__(self, min_sec: float = 2.5, max_sec: float = 12.0) -> None:
        self.min_sec = min_sec
        self.max_sec = max_sec

    def segment(self, _audio_path: str) -> list[SpeechSegment]:
        # Placeholder: replace with real Silero VAD integration.
        return [SpeechSegment(start_sec=0.0, end_sec=5.0)]
