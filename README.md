# 🎤 Local Voice Assistant

A fully local, privacy-friendly voice assistant that listens, thinks, and talks back — powered by **RealtimeSTT**, **Ollama (Llama 3.2)**, and **pyttsx3**.

No cloud APIs. No internet required after setup. Everything runs on your machine.

## Features

-  **Real-time speech-to-text** using [RealtimeSTT](https://github.com/KoljaB/RealtimeSTT)
-  **Local LLM responses** via [Ollama](https://ollama.com) running `llama3.2`
-  **Text-to-speech** using `pyttsx3` (offline, works without internet)
-  **No feedback loop** — the microphone is automatically muted while the assistant is speaking, so it never transcribes its own voice
-  Fresh TTS engine instance on every reply (avoids the common `pyttsx3` bug where the engine freezes after the first sentence)

## Requirements

- Python 3.10+
- [Ollama](https://ollama.com) installed and running locally
- A working microphone and speaker

## Installation

1. Clone this repository:
```bash
   git clone https://github.com/hindammar000/local-voice-assistant.git
   cd voice-assistant
```

2. Install the Python dependencies:
```bash
   pip install ollama pyttsx3 RealtimeSTT
```

3. Pull the LLM model with Ollama:
```bash
   ollama pull llama3.2
```

4. Make sure the Ollama server is running:
```bash
   ollama serve
```

## Usage

Run the assistant:

```bash
python voice_assistant.py
```

- Speak naturally into your microphone — the assistant will transcribe what you say.
- It sends your message to the local `llama3.2` model via Ollama and replies both in text (console) and voice.
- Say **"exit"** at any time to end the session.

## How It Works

1. `RealtimeSTT` continuously listens to the microphone and converts speech to text.
2. The transcribed text is sent to `llama3.2` through the Ollama API for a response.
3. The response is spoken aloud using `pyttsx3`.
4. The microphone is muted during playback (`recorder.set_microphone(False)`) and any buffered audio is cleared afterward (`recorder.clear_audio_queue()`) to prevent the assistant from hearing and re-transcribing its own voice.

## Customization

- **Speech rate**: change `engine.setProperty("rate", 200)` in `speak()`.
- **Voice (male/female)**: list available system voices and pick one by name:
```python
  import pyttsx3
  engine = pyttsx3.init()
  for v in engine.getProperty("voices"):
      print(v.id, "-", v.name)
```
  Then set:
```python
  engine.setProperty("voice", "<voice_id_here>")
```
- **LLM model**: swap `"llama3.2"` for any other model you've pulled with Ollama.
- **STT language**: change `language="en"` in `AudioToTextRecorder(...)` to another language code.

## Known Limitations

- `pyttsx3` relies on your OS's installed TTS voices (SAPI5 on Windows), so available voices vary by system.
- Response speed depends on your machine's hardware and the size of the local LLM.

## License

MIT

## Author 

HIND AMMAR

MIT
