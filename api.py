from fastapi import FastAPI
from pydantic import BaseModel
from chatbot import send_message
app=FastAPI()
@app.get("/")
def home():
    return {"message": "Chatbot API is running"}

class ChatRequest(BaseModel):
    user_message:str

@app.post("/chat")
def chat(request:ChatRequest):
    return {"response":send_message(request.user_message)}