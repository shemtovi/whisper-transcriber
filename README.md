# Whisper Transcriber 🎤 → 📝

A containerized service for **real-time speech-to-text transcription** using [OpenAI Whisper](https://github.com/openai/whisper).

## Features
- 🎧 Records audio from microphone
- 📝 Transcribes speech into text using Whisper
- 🐳 Fully containerized with Docker
- 🌍 Supports multiple languages (auto-detection)

## How It Works
1. `recorder.py` captures live audio via `sounddevice`.
2. `transcriber.py` loads a Whisper model and converts audio → text.
3. `main.py` ties them together.

## Project Structure
