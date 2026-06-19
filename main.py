import os
from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from typing import List, Optional

app = FastAPI(
    title="Blando AI API",
    description="Motor tecnológico de Braudicomputadora Inc. para la gestión automatizada de aplicaciones en Brancher.ai",
    version="1.0.0"
)

# Base de datos estática de las aplicaciones integradas en Brancher.ai
BRANCHER_APPS = [
    {
        "id": "blando-chat-ia",
        "name": "Blando Chat IA o AI Chatbot",
        "description": "Soy Blando AI o IA la inteligencia artificial de Braudicomputadora AI y la misma Braudicomputadora",
        "url": "https://app.brancher.ai/02bc929e-b5f6-4f7b-85e2-a90a655d30b4"
    },
    {
        "id": "meme-generator",
        "name": "Meme e Imagen Generator Blando AI",
        "description": "A meme e Imagen generator powered by Blando AI",
        "url": "https://app.brancher.ai/d49b6228-3219-40b4-bd1a-afc8c628c335"
    },
    {
        "id": "midjourney-prompt",
        "name": "Midjourney Prompt Generator Blando AI",
        "description": "Create detailed prompts for Text-to-image AI program, Midjourney. And Blando AI",
        "url": "https://app.brancher.ai/91bfab98-37ea-47f0-a205-6b6a2becc7c8"
    },
    {
        "id": "ai-teacher",
        "name": "AI Teacher and Blando AI",
        "description": "Easily understand complex concepts and improve your learning in a variety of subjects. And Blando AI",
        "url": "https://app.brancher.ai/ac711c1d-6f7d-48b3-b7df-f1c2fcf02464"
    },
    {
        "id": "competitor-analysis",
        "name": "Competitor Analysis and Blando AI",
        "description": "Designed to analyze and compare the strengths and weaknesses of competitors in a market to inform strategic decision-making. And Blando AI",
        "url": "https://app.brancher.ai/4efb2fc1-b712-46be-adfa-1474c49b222d"
    }
]

class UserQuery(BaseModel):
    message: str

@app.get("/")
def home():
    return {
        "status": "online",
        "engine": "Blando AI",
        "developer": "Braudicomputadora Inc.",
        "brancher_profile": "https://app.brancher.ai/user/QEy95YETiYWy"
    }

@app.get("/apps")
def get_apps():
    return {"apps": BRANCHER_APPS}

@app.post("/chat")
def chat_agent(query: UserQuery):
    user_message = query.message.lower()
    
    # Lógica de enrutamiento automático basada en el mensaje del usuario
    selected_app = None
    for app_item in BRANCHER_APPS:
        # Buscar palabras clave sencillas para emparejar la mejor herramienta
        keywords = app_item["id"].split("-")
        if any(kw in user_message for kw in keywords) or any(kw in user_message for kw in app_item["name"].lower().split()):
            selected_app = app_item
            break
            
    if selected_app:
        return {
            "response": f"Para ayudarte con tu solicitud, Blando AI te recomienda utilizar la herramienta especializada: {selected_app['name']}.",
            "action": "recommendation",
            "app_details": selected_app
        }
    
    return {
        "response": "Hola, soy Blando AI de Braudicomputadora Inc. ¿En qué puedo ayudarte hoy con nuestro ecosistema tecnológico?",
        "action": "general_chat",
        "app_details": None
    }

if __name__ == "__main__":
    import uvicorn
    port = int(os.environ.get("PORT", 8000))
    uvicorn.run(app, host="0.0.0.0", port=port)
