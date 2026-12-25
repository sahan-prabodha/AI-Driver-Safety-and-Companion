import os
os.environ["HF_HUB_DISABLE_SYMLINKS_WARNING"] = "1"

import re
import numpy as np
import sounddevice as sd
from faster_whisper import WhisperModel

modelSize = "base.en"
sampleRate = 16000
chunkSeconds = 0.1
speechThreshold = 0.015
silenceSeconds = 1.0
maxWaitSeconds = 8
maxSpeechSeconds = 10

model = WhisperModel(modelSize, device="cpu", compute_type="int8")

def getVolume(chunk):
    return float(np.sqrt(np.mean(chunk ** 2)))

def recordUntilSilence():
    chunkSize = int(sampleRate * chunkSeconds)
    maxWaitChunks = int(maxWaitSeconds / chunkSeconds)
    maxSilentChunks = int(silenceSeconds / chunkSeconds)
    maxSpeechChunks = int(maxSpeechSeconds / chunkSeconds)

    preRoll = []
    recorded = []
    speechStarted = False
    waitedChunks = 0
    silentChunks = 0

    with sd.InputStream(
        samplerate=sampleRate, channels=1, dtype="float32", blocksize=chunkSize
    ) as stream:
        while True:
            chunk, overflowed = stream.read(chunkSize)
            chunk = chunk.flatten()
            isLoud = getVolume(chunk) > speechThreshold

            if not speechStarted:
                preRoll.append(chunk)
                preRoll = preRoll[-3:]
                waitedChunks += 1
                if isLoud:
                    speechStarted = True
                    recorded = list(preRoll)
                elif waitedChunks >= maxWaitChunks:
                    return None
            else:
                recorded.append(chunk)
                silentChunks = 0 if isLoud else silentChunks + 1
                if silentChunks >= maxSilentChunks or len(recorded) >= maxSpeechChunks:
                    break

    return np.concatenate(recorded)

def listen():
    audio = recordUntilSilence()
    if audio is None:
        return ""
    segments, info = model.transcribe(
        audio, language="en", beam_size=1, vad_filter=True
    )
    return " ".join(segment.text.strip() for segment in segments).strip()

def cleanText(text):
    return re.sub(r"[^a-z' ]", "", text.lower()).strip()

if __name__ == "__main__":
    print("Say 'goodbye' to stop.")
    while True:
        print("Listening...")
        heardText = listen()
        print("You said:", heardText)
        if "goodbye" in cleanText(heardText):
            break