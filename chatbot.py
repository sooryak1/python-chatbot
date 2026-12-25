from dotenv import load_dotenv
from google import genai
import os
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client=genai.Client(api_key=api_key)
chat=client.chats.create(
    model="gemini-3.5-flash-lite",
    config={
        "system_instruction": "You are a helpful Python tutor. Explain things in simple language."
    }
)
while True:
    user_input=input("You: ")
    if user_input=="exit":
        break
    try:
        response=chat.send_message(user_input)
        print("bot: ",response.text)
    except Exception as e:
        print("Sorry, something went wron. Please try again.")
    # print("history",chat.get_history())