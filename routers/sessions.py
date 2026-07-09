import json
import os
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/sessions", tags=["sessions"])

DATA_PATH = os.path.join(os.path.dirname(__file__), "..", "data", "sessions.json")


def _load_sessions():
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


@router.get("")
def get_sessions():
    """Return all sessions (without full transcripts, for a lightweight sidebar list)."""
    sessions = _load_sessions()
    return [
        {
            "id": s["id"],
            "title": s["title"],
            "date": s["date"],
            "preview": s["preview"],
        }
        for s in sessions
    ]


@router.get("/{session_id}")
def get_session(session_id: str):
    """Return one session including its full transcript."""
    sessions = _load_sessions()
    for s in sessions:
        if s["id"] == session_id:
            return s
    raise HTTPException(status_code=404, detail="Session not found")
