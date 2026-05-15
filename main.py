from fastapi import FastAPI
from app.routes.chatbot import router

app = FastAPI(title="E-Commerce Support Bot")
app.include_router(router)

@app.get("/")
def home():
    return {"message": "Chatbot is running!"}
