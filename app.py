from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
import orchestrator

app = FastAPI(title="EquiFlow API")

# Configure CORS for the React frontend
app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    type: str
    content: str
    props: dict | None = None

@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(request: ChatRequest):
    """
    Receives a message from the user and delegates it to the orchestrator logic.
    Returns the appropriate JSON payload including generative UI components if needed.
    """
    response_data = orchestrator.process_message(request.message)
    
    return ChatResponse(
        type=response_data.get("type", "agent"),
        content=response_data.get("content", ""),
        props=response_data.get("props")
    )

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8000)
