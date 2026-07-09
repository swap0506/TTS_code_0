# backend/services/job_store.py
JOBS = {}  # job_id -> {"status": "pending" | "done" | "error", "audio_url": str|None, "error": str|None}

def create_job(job_id: str):
    JOBS[job_id] = {"status": "pending", "audio_url": None, "error": None}

def set_done(job_id: str, audio_url: str):
    JOBS[job_id] = {"status": "done", "audio_url": audio_url, "error": None}

def set_error(job_id: str, message: str):
    JOBS[job_id] = {"status": "error", "audio_url": None, "error": message}

def get_job(job_id: str):
    return JOBS.get(job_id)