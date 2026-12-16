import wave
import winsound
from pathlib import Path
from piper import PiperVoice
import time

baseFolder = Path(__file__).parent
voicePath = baseFolder / "voices" / "en_US-lessac-medium.onnx"
outputPath = baseFolder / "reply.wav"

voice = PiperVoice.load(str(voicePath))

def speak(text):
    startTime = time.perf_counter()
    with wave.open(str(outputPath), "wb") as wavFile:
        voice.synthesize_wav(text, wavFile)
    print(f"[voice made in {time.perf_counter() - startTime:.1f}s]")
    winsound.PlaySound(str(outputPath), winsound.SND_FILENAME)
if __name__ == "__main__":
    speak("Hello, I am Drivy, your driving companion.")