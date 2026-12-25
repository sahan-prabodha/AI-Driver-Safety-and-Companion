import time
import winsound
from ai_companion.chatTest import getReply, warmUp
from ai_companion.speechInput import listen, cleanText
from ai_companion.speechOutput import speak

exitWords = ["goodbye", "good bye"]
offlineReply = "Sorry, my thinking engine is offline. Please check Ollama."

def runCompanion():
    print("Drivy is starting...")
    try:
        warmUp()
    except ConnectionError:
        print("Ollama is not running.")
    speak("Hi, I'm Drivy. I'm ready when you are.")

    while True:
        print("Listening...")
        winsound.Beep(900, 120)
        heardText = listen().replace("’", "'")
        if len(heardText) < 2:
            continue
        print("You said:", heardText)

        if any(word in cleanText(heardText) for word in exitWords):
            speak("Goodbye. Drive safe!")
            break

        startTime = time.perf_counter()
        try:
            reply = getReply(heardText)
        except ConnectionError:
            reply = offlineReply
        print(f"Drivy: {reply}")
        print(f"[thinking took {time.perf_counter() - startTime:.1f}s]")
        speak(reply)

if __name__ == "__main__":
    runCompanion()