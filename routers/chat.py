import uuid
from fastapi import APIRouter, HTTPException, BackgroundTasks
from pydantic import BaseModel
from typing import Optional

from routers.sessions import _load_sessions
from services.llm_service import generate_answer
from services.tts_service import generate_speech
from services.job_store import create_job, set_done, set_error, get_job

router = APIRouter(tags=["chat"])


class ChatRequest(BaseModel):
    session_id: str
    question: str
    language: str = "en"
    gender: str = "female"
    speak: bool = True


class ChatResponse(BaseModel):
    answer: str
    job_id: Optional[str] = None   # frontend polls /tts/status/{job_id} for audio


def _run_tts_job(job_id: str, text: str, language: str, gender: str):
    try:
        audio_url = generate_speech(text=text, language=language, gender=gender)
        set_done(job_id, audio_url)
    except Exception as e:
        set_error(job_id, str(e))


@router.post("/chat", response_model=ChatResponse)
async def chat(req: ChatRequest, background_tasks: BackgroundTasks):
    sessions = _load_sessions()
    session = next((s for s in sessions if s["id"] == req.session_id), None)
    if session is None:
        raise HTTPException(status_code=404, detail="Session not found")

    try:
        answer = await generate_answer(
            transcript=session["transcript"], question=req.question, language=req.language
        )
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"LLM service unavailable: {e}")

    job_id = None
    if req.speak:
        job_id = uuid.uuid4().hex
        create_job(job_id)
        background_tasks.add_task(_run_tts_job, job_id, answer, req.language, req.gender)

    return ChatResponse(answer=answer, job_id=job_id)


@router.get("/tts/status/{job_id}")
def tts_status(job_id: str):
    job = get_job(job_id)
    if job is None:
        raise HTTPException(status_code=404, detail="Job not found")
    return job