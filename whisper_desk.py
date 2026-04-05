# WhisperDesk - Day 9
# Talk to your laptop and it types what you say. Offline.
# faster-whisper + sounddevice + pyautogui

import sounddevice as sd
import numpy as np
import pyautogui
import time
from faster_whisper import WhisperModel

# ─────────────────────────────────────────────
#  CONFIG
# ─────────────────────────────────────────────

SAMPLE_RATE     = 16000   # whisper needs 16kHz
RECORD_SECONDS  = 5       # how long to record each time
MODEL_SIZE      = "tiny"  # tiny=fast, base=better, small=best but slow
SILENCE_THRESH  = 0.01    # below this = silence, don't transcribe
TYPE_DELAY      = 0.05    # seconds between keystrokes

# ─────────────────────────────────────────────
#  LOAD WHISPER MODEL
# ─────────────────────────────────────────────

print("\n--- WhisperDesk ---")
print(f"Loading Whisper {MODEL_SIZE} model...")
print("(first load takes ~30 seconds, after that it's fast)\n")

# cpu = runs on CPU, int8 = compressed for speed
model = WhisperModel(MODEL_SIZE, device="cpu", compute_type="int8")
print("Model loaded. Ready.\n")

# ─────────────────────────────────────────────
#  RECORD AUDIO
# ─────────────────────────────────────────────

def record_audio(seconds):
    """Record audio from mic for X seconds. Returns numpy array."""
    print(f"Recording for {seconds}s... speak now!")
    audio = sd.rec(
        int(seconds * SAMPLE_RATE),
        samplerate=SAMPLE_RATE,
        channels=1,
        dtype="float32"
    )
    sd.wait()  # wait until recording is done
    print("Done recording.")
    return audio.flatten()


def is_silent(audio):
    """Check if the audio is just silence/noise."""
    return np.abs(audio).mean() < SILENCE_THRESH


# ─────────────────────────────────────────────
#  TRANSCRIBE
# ─────────────────────────────────────────────

def transcribe(audio):
    """
    Send audio to faster-whisper and get text back.
    faster-whisper needs audio as float32 numpy array at 16kHz.
    """
    segments, info = model.transcribe(audio, language="en", beam_size=1)
    text = " ".join([seg.text for seg in segments]).strip()
    return text


# ─────────────────────────────────────────────
#  TYPE TEXT
# ─────────────────────────────────────────────

def type_text(text):
    """
    Use pyautogui to type the transcribed text
    wherever the cursor currently is.
    3 second delay so you can click where you want the text.
    """
    if not text:
        return

    print(f"Typing in 3 seconds: {text}")
    print("Click where you want the text now!")
    time.sleep(3)

    # type it out character by character
    pyautogui.typewrite(text + " ", interval=TYPE_DELAY)
    print("Typed!\n")


# ─────────────────────────────────────────────
#  MAIN LOOP
# ─────────────────────────────────────────────

def main():
    print("Commands:")
    print("  Press ENTER to record")
    print("  Type 'q' + ENTER to quit")
    print("  Type 's X' + ENTER to change record seconds (e.g. 's 10')")
    print("  Type 'notype' + ENTER to just transcribe without typing")
    print()

    record_secs = RECORD_SECONDS
    auto_type   = True

    while True:
        try:
            cmd = input("Press ENTER to record (or command): ").strip().lower()

            if cmd == "q":
                print("Bye!")
                break

            elif cmd.startswith("s "):
                try:
                    record_secs = int(cmd.split()[1])
                    print(f"Recording time set to {record_secs}s\n")
                except:
                    print("Usage: s 10\n")
                continue

            elif cmd == "notype":
                auto_type = not auto_type
                print(f"Auto-type: {'ON' if auto_type else 'OFF'}\n")
                continue

            # record audio
            audio = record_audio(record_secs)

            # check for silence
            if is_silent(audio):
                print("Too quiet — nothing detected. Try speaking louder.\n")
                continue

            # transcribe
            print("Transcribing...")
            start = time.time()
            text  = transcribe(audio)
            elapsed = time.time() - start

            if not text:
                print("Nothing transcribed. Try again.\n")
                continue

            print(f"Heard: {text}")
            print(f"({elapsed:.1f}s transcription time)\n")

            # type it
            if auto_type:
                type_text(text)
            else:
                print(f"Result: {text}\n")

        except KeyboardInterrupt:
            print("\nType 'q' to quit.\n")
        except Exception as e:
            print(f"Error: {e}\n")


if __name__ == "__main__":
    main()
