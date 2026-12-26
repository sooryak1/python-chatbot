from dotenv import load_dotenv
from google import genai
import os
import json
load_dotenv()
api_key = os.getenv("GEMINI_API_KEY")
client=genai.Client(api_key=api_key)

with open("chat_history.json","r") as file:
    history=json.load(file)
    
gemini_history = []

for message in history:
    gemini_history.append({
        "role": message["role"],
        "parts": [
            {"text": message["text"]}
        ]
})
chat=client.chats.create(
    model="gemini-3.5-flash-lite",
    history=gemini_history,
    config={
        "system_instruction": "You are a helpful Python tutor. Explain things in simple language."
    }
)

def send_message(user_input):
    response=chat.send_message(user_input)
    
    history.append({
                "role": "user",
                "text": user_input
        })
    
    history.append({
                "role": "model",
                "text": response.text
    })
    
    with open("chat_history.json", "w") as file:
        json.dump(history, file, indent=2)
    return response.text

if __name__ == "__main__":

 while True:
    user_input=input("You: ")
    if user_input=="exit":
        break
    try:
        print("Bot: ")
        bot_response=""
        response=chat.send_message_stream(user_input)
        
        for chunk in response:
            print(chunk.text,end="",flush="True")
            bot_response+=chunk.text
        print()  #print "You" in the next line.
        with open("chat_history.json", "w") as file:
            json.dump(history, file, indent=2)
    except Exception as e:
        print("Sorry, something went wrong. Please try again.")
        print("Error:", e)
        
    history.append({
            "role": "user",
            "text": user_input
    })

    history.append({
            "role": "model",
            "text": bot_response
    })

    # print("history",chat.get_history())