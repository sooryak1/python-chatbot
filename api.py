from fastapi import FastAPI
from pydantic import BaseModel
from chatbot import send_message
from fastapi.middleware.cors import CORSMiddleware
from qwen import send_qwen_message
app=FastAPI()

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
@app.get("/")
def home():
    return {"message": "Chatbot API is running"}

class ChatRequest(BaseModel):
    user_message:str
    model:str

@app.post("/chat")
def chat(request: ChatRequest):

    if request.model == "qwen":
        response = send_qwen_message(request.user_message)
    else:
        response = send_message(request.user_message)

    return {"response": response}
