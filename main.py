from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel
import requests

from services.tts_service import generate_speech

app = FastAPI(title="Session AI Backend")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:5173"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.mount("/audio", StaticFiles(directory="generated_audio"), name="audio")


class ChatRequest(BaseModel):
    session_id: str
    question: str
    language: str = "en"
    gender: str = "female"
    transcript: str | None = None


@app.get("/")
def home():
    return {"message": "Session AI backend is running"}


@app.post("/chat")
def chat(payload: ChatRequest):
    try:
        language_instruction = (
            "Respond in Hindi."
            if payload.language == "hi"
            else "Respond in English."
        )

        prompt = f"""
You are a helpful session assistant.

Answer only using the session information below.
{language_instruction}

Session transcript:
{payload.transcript or "No transcript was provided."}

User question:
{payload.question}

Give a clear and concise answer.
"""

        ollama_response = requests.post(
            "http://localhost:11434/api/generate",
            json={
                "model": "qwen2.5:1.5b",
                "prompt": prompt,
                "stream": False,
            },
            timeout=120,
        )

        ollama_response.raise_for_status()
        result = ollama_response.json()

        # Ollama text answer comes here
        answer = result.get("response", "").strip()

        if not answer:
            answer = "The model did not generate an answer."

        # Qwen TTS converts the answer into a WAV file here
        audio_url = None

        try:
            audio_url = generate_speech(
                text=answer,
                language=payload.language,
                gender=payload.gender,
            )
        except Exception as tts_error:
            print("TTS failed:", tts_error)

        # Send both text and audio URL to React frontend
        return {
            "answer": answer,
            "audio_url": audio_url,
        }

    except requests.exceptions.ConnectionError:
        raise HTTPException(
            status_code=503,
            detail="Ollama is not running. Check Ollama on port 11434.",
        )

    except Exception as error:
        raise HTTPException(status_code=500, detail=str(error))