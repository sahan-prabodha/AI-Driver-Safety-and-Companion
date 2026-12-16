import re  #python regex tool,used tp split sentences
from ollama import chat
import time
from ai_companion.speechOutput import speak

modelName = "llama3.2:1b"

systemPrompt = ( #companion's personality and rules
    "You are Drivy, a friendly voice companion for a driver. "
    "Reply in 1 or 2 short sentences only, even for complex questions. "
    "Be warm, calm and casual. "
    "Never use emojis, lists or markdown, because your reply is spoken aloud. "
    "Never assume how long the driver has been driving."
    "If the driver says they cannot drive or need help, tell them to pull over somewhere safe. "
    "You have no GPS, maps or internet, so never claim to know nearby places. "
)

exampleMessages = [
    {"role": "user", "content": "What is the capital of Japan?"},
    {"role": "assistant", "content": "It's Tokyo. Want another fun fact?"},
    {"role": "user", "content": "Explain how a rainbow forms."},
    {"role": "assistant", "content": "Sunlight bends inside raindrops and splits into colors. Pretty neat, right?"},
]

#fixed replies
sleepyWords = [
    "sleepy", "tired", "drowsy", "sleep", "exhausted", "dizzy",
    "can't drive", "cant drive", "cannot drive", "need a break",
    "eyes closing", "nodding off",
]
sleepyReply = "Let's be safe. Please pull over at the next safe spot and rest for a bit."
locationWords = ["nearest", "nearby", "near me", "rest stop", "rest place", "petrol", "gas station", "directions", "navigate"]
locationReply = "I don't have maps or GPS, so I can't find places. Please look for a well-lit, safe spot to stop, like a petrol station."

history = []
maxHistoryMessages = 6 #3 exchanges of user and assistant messages

def limitSentences(text, maxSentences=2): #split text into sentences and limit to maxSentences
    sentences = re.split(r"(?<=[.!?])\s+", text.strip())
    return " ".join(sentences[:maxSentences])

#answers for fixed replies
def getReply(userText):
    lowerText = userText.lower()
    if any(word in lowerText for word in sleepyWords):
        return sleepyReply
    if any(word in lowerText for word in locationWords):
        return locationReply
#----------------------------
    history.append({"role": "user", "content": userText})
    messages = (
        [{"role": "system", "content": systemPrompt}]
        + exampleMessages
        + history 
    )
    response = chat(
        model=modelName,
        messages=messages,
        options={"num_predict": 80, "temperature": 0.7},
    )
    reply = limitSentences(response.message.content)

    history.append({"role": "assistant", "content": reply})
    history[:] = history[-maxHistoryMessages:]
    return reply

if __name__ == "__main__":
    print("Drivy is ready. Type 'quit' to exit.")
    while True:
        userText = input("You: ")
        if userText.lower() == "quit":
            break
        startTime = time.perf_counter()
        reply = getReply(userText)
        print(f"Drivy: {reply}")
        print(f"[LLM replied in {time.perf_counter() - startTime:.1f}s]")
        speak(reply)