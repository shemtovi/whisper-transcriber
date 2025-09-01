from recorder import AudioRecorder
from transcriber import WhisperTranscriber
import numpy as np

def main():
    recorder = AudioRecorder()
    transcriber = WhisperTranscriber("base")

    print("🎤 Recording for 5 seconds...")
    audio_data = recorder.record(duration=5)
    audio_data = np.concatenate(list(audio_data), axis=0)

    print("📝 Transcribing...")
    text = transcriber.transcribe(audio_data)
    print("✅ Transcription:", text)

if __name__ == "__main__":
    main()
