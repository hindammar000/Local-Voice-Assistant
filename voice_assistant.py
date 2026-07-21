from multiprocessing import freeze_support
import ollama
import pyttsx3
from RealtimeSTT import AudioToTextRecorder


def speak(text: str, recorder: AudioToTextRecorder):
    """
    Create a fresh pyttsx3 engine every time we want to speak.
    This avoids the common bug where the engine 'freezes' after
    the first runAndWait() call and stops producing audio.

    We also mute the microphone while speaking so the assistant
    doesn't hear/transcribe its own voice (feedback loop).

    IMPORTANT: `recorder.use_microphone` is a multiprocessing.Value
    under the hood. Setting `recorder.use_microphone = False` directly
    REPLACES that shared object and does nothing to the background
    audio process. We must use `recorder.set_microphone()` instead,
    which correctly updates `.value` on the shared object.
    """
    # Mute mic before speaking (correct way)
    recorder.set_microphone(False)

    engine = pyttsx3.init()
    engine.setProperty("rate", 170)  # سرعة الكلام
    engine.say(text)
    engine.runAndWait()
    engine.stop()
    del engine

    # Small delay to let speaker echo fully die out before re-enabling mic
    import time
    time.sleep(0.3)

    # Unmute mic after speaking
    recorder.set_microphone(True)

    # Discard any stray audio that may have been buffered while muted/toggling
    recorder.clear_audio_queue()


def main():
    # Speech-to-Text recorder
    recorder = AudioToTextRecorder(
        language="en"
    )

    print("🎤 Voice Assistant Started!")
    print("Say 'exit' to quit.\n")

    while True:
        print("Listening...")
        text = recorder.text().strip()

        if not text:
            continue

        print(f"\nYou: {text}")

        if text.lower() == "exit":
            print("Goodbye!")
            speak("Goodbye!", recorder)
            break

        response = ollama.chat(
            model="llama3.2",
            messages=[
                {
                    "role": "system",
                    "content": (
                        "You are a friendly voice assistant. "
                        "Answer briefly and naturally. "
                        "Always reply in English."
                    ),
                },
                {
                    "role": "user",
                    "content": text,
                },
            ],
        )

        answer = response["message"]["content"]
        print(f"Assistant: {answer}\n")

        # Speak the answer using a fresh engine instance
        speak(answer, recorder)


if __name__ == "__main__":
    freeze_support()
    main()
