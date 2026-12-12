from ollama import chat

modelName = "llama3.2:1b"

def getReply(userText):
    response = chat(
        model=modelName,
        messages=[{"role": "user", "content": userText}],
    )
    return response.message.content

if __name__ == "__main__":
    userText = input("You: ")
    print("Companion:", getReply(userText))