import json
import queue
import time
from pathlib import Path
import sounddevice as sd
from vosk import Model, KaldiRecognizer, SetLogLevel

SetLogLevel(-1)

baseFolder = Path(__file__).parent
modelFolderName = "vosk-model-small-en-in-0.4"
modelPath = baseFolder / "models" / modelFolderName
sampleRate = 16000

model = Model(str(modelPath))
audioQueue = queue.Queue()

def audioCallback(indata, frames, timeInfo, status):
    audioQueue.put(bytes(indata))

def listen(timeoutSeconds=10):
    recognizer = KaldiRecognizer(model, sampleRate)
    while not audioQueue.empty():
        audioQueue.get()
    startTime = time.time()
    with sd.RawInputStream(
        samplerate=sampleRate,
        blocksize=4000,
        dtype="int16",
        channels=1,
        callback=audioCallback,
    ):
        while time.time() - startTime < timeoutSeconds:
            data = audioQueue.get()
            if recognizer.AcceptWaveform(data):
                text = json.loads(recognizer.Result())["text"]
                if text:
                    return text
    return json.loads(recognizer.FinalResult())["text"]

if __name__ == "__main__":
    print("Say 'quit' to stop.")
    while True:
        print("Listening...")
        heardText = listen()
        print("You said:", heardText)
        if heardText in ("quit", "quite"):
            break