import os
from dotenv import load_dotenv

from google import genai
from google.genai import types

load_dotenv()

API_KEY = os.getenv("GEMINI_API_KEY")

if not API_KEY:
    print("❌ Error: GEMINI_API_KEY එක .env file එකේ set කරලා නැත!")
    exit()

client = genai.Client(api_key=API_KEY)

config = types.GenerateContentConfig(
    system_instruction="You are a helpful and friendly AI assistant.",
    temperature=0.7,
)

chat = client.chats.create(model="gemini-3.5-flash-lite", config=config)

print("🤖 AI Chatbot Started! (Type 'exit' to quit)\n" + "=" * 42)

while True:
    try:
        user_input = input("You: ")

        if user_input.lower() == "exit":
            print("🤖 AI: Goodbye Thisum! Have a great day! 👋")
            break

        print("⏳ AI is thinking...")

        response = chat.send_message(user_input)

        print(f"🤖 AI: {response.text}\n")

    except Exception as e:
        print(f"\n❌ Error එකක් ආවා: {e}\n")
