from dotenv import load_dotenv
from fastapi import FastAPI, HTTPException
from app.schemas import ChatRequest, ChatResponse, ServicesResponse
from app.factory import build_provider

load_dotenv()

app = FastAPI(title="Local LLM Test API", version="1.0.0")
chat_provider = build_provider()

@app.get("/health")
def health():
    return {"status": "ok", "provider": chat_provider.name}

@app.post("/chat", response_model=ChatResponse)
def chat(payload: ChatRequest):
    try:
        answer = chat_provider.chat(payload.message, payload.system_message)
        return ChatResponse(provider=chat_provider.name, answer=answer)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))
    
@app.post("/services", response_model=ServicesResponse)
def chat(payload: ChatRequest):
    try:
        answer = chat_provider.chat(payload.message, payload.system_message)
        return ServicesResponse(provider=chat_provider.name, result=answer)
    except Exception as exc:
        raise HTTPException(status_code=500, detail=str(exc))