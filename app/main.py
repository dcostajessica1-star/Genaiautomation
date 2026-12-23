
from fastapi import FastAPI
import requests

app = FastAPI(
    title="Multimodal RAG Chatbot",
    description="Document-based AI question answering system",
    version="1.0.0"
)


@app.get("/")
def home():
    return {
        "message": "Welcome to Multimodal RAG Chatbot",
        "status": "Running"
    }


@app.get("/health")
def health_check():
    return {
        "status": "healthy",
        "application": "Multimodal RAG"
    }


@app.get("/ollama-health")
def ollama_health():

    try:
        response = requests.get(
            "http://localhost:11434/api/tags",
            timeout=5
        )

        response.raise_for_status()

        return {
            "status": "connected",
            "ollama": response.json()
        }

    except requests.RequestException as error:
        return {
            "status": "disconnected",
            "error": str(error)
        }
