from dotenv import load_dotenv
from google import genai
import os
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client=genai.Client(api_key=api_key)
while True:
    user_input=input("You: ")
    if user_input=="exit":
        break
    response=client.models.generate_content(
        model="gemini-3.5-flash-lite",
        contents=user_input
    )
    print("bot: ",response.text)