import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

api_key = os.getenv("OPENAI_API_KEY")

if not api_key:
    raise ValueError("API key not found!")

client = OpenAI(api_key=api_key)

chat_history = []

print("Welcome to My AI Chatbot!")
print("Type 'bye' or 'exit' to stop.\n")

while True:
    message = input("You: ").strip()

    if message.lower() in ["bye", "exit"]:
        print("Bot: Goodbye!")
        break

    if not message:
        print("Bot: Please enter a message.")
        continue

    chat_history.append({
        "role": "user",
        "content": message
    })

    try:
        response = client.responses.create(
            model="gpt-6-luna",
            instructions="You are a helpful AI assistant. Answer clearly and simply.",
            input=chat_history,
            max_output_tokens=120
        )

        bot_reply = response.output_text

        chat_history.append({
            "role": "assistant",
            "content": bot_reply
        })

        print("Bot:", bot_reply)

    except Exception as error:
        chat_history.pop()
        print("API Error:", error)