from fastapi import APIRouter, HTTPException
from pydantic import BaseModel
from typing import Optional

from services.tts_service import synthesize_speech

router = APIRouter(prefix="/tts", tags=["tts"])


class TTSRequest(BaseModel):
    text: str
    language: str = "en"   # "en" or "hi"
    gender: str = "female"  # "male" or "female"


class TTSResponse(BaseModel):
    audio_url: Optional[str] = None


@router.post("", response_model=TTSResponse)
async def tts(req: TTSRequest):
    try:
        audio_url = await synthesize_speech(
            text=req.text, language=req.language, gender=req.gender
        )
    except Exception as e:
        raise HTTPException(status_code=503, detail=f"TTS service unavailable: {e}")
    return TTSResponse(audio_url=audio_url)
