import os

from fastapi import FastAPI, HTTPException
from pydantic import BaseModel
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

# Create OpenAI client
client = OpenAI(
    base_url=os.getenv("AZURE_OPENAI_ENDPOINT"),
    api_key=os.getenv("AZURE_OPENAI_API_KEY"),
)

# Create FastAPI application
app = FastAPI()


# Define request structure
class ChatRequest(BaseModel):
    message: str


# Health endpoint
@app.get("/health")
def health():
    return {"status": "Running from Azure Container Registry!"}


# Chat endpoint
@app.post("/chat")
def chat(request: ChatRequest):
    try:
        user_message = request.message

        # Send message to LLM
        response = client.responses.create(
            model=os.getenv("AZURE_OPENAI_MODEL"),
            input=user_message,
        )

        # Extract AI response
        ai_response = response.output_text

        return {"reply": ai_response}

    except Exception:
        raise HTTPException(
            status_code=500,
            detail="Something went wrong while generating the AI response.",
        )
