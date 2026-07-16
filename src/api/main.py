from fastapi import FastAPI

from pydantic import BaseModel


from src.ecommerce_assistant.agent.service import shopping_agent

app = FastAPI()


class ChatRequest(BaseModel):
    query: str


class ChatResponse(BaseModel):
    response: str


@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/chat", response_model=ChatResponse)
def chat(request: ChatRequest):
    return ChatResponse(response=shopping_agent.chat(request.query))
