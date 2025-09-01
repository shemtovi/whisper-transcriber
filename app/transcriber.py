import whisper
import numpy as np

class WhisperTranscriber:
    def __init__(self, model_name="base"):
        print(f"Loading Whisper model: {model_name}")
        self.model = whisper.load_model(model_name)

    def transcribe(self, audio_array, samplerate=16000):
        """Transcribe numpy audio array"""
        audio = whisper.pad_or_trim(audio_array.flatten())
        mel = whisper.log_mel_spectrogram(audio).to(self.model.device)
        _, probs = self.model.detect_language(mel)
        print("Detected language:", max(probs, key=probs.get))
        result = self.model.transcribe(audio_array, fp16=False)
        return result["text"]
