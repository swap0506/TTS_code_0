import uuid
from pathlib import Path
from TTS.api import TTS

BASE_DIR = Path(__file__).resolve().parent.parent
AUDIO_DIR = BASE_DIR / "generated_audio"
SPEAKER_DIR = BASE_DIR / "speaker_wavs"

AUDIO_DIR.mkdir(exist_ok=True)

MODEL_NAME = "tts_models/multilingual/multi-dataset/xtts_v2"

print("Loading XTTS v2 model...")
tts = TTS(MODEL_NAME, gpu=False)

VOICE_MAP = {
    ("hi", "male"): SPEAKER_DIR / "hindi_male.wav",
    ("hi", "female"): SPEAKER_DIR / "hindi_female.wav",

    # Same Indian Hindi reference voices will speak English too
    ("en", "male"): SPEAKER_DIR / "hindi_male.wav",
    ("en", "female"): SPEAKER_DIR / "hindi_female.wav",
}


def generate_speech(text: str, language: str, gender: str) -> str:
    language = language.lower().strip()
    gender = gender.lower().strip()

    if language not in {"en", "hi"}:
        raise ValueError("Language must be 'en' or 'hi'.")

    if gender not in {"male", "female"}:
        raise ValueError("Gender must be 'male' or 'female'.")

    speaker_wav = VOICE_MAP[(language, gender)]

    if not speaker_wav.exists():
        raise FileNotFoundError(
            f"Voice file missing: {speaker_wav}\n"
            f"Add hindi_male.wav and hindi_female.wav inside: {SPEAKER_DIR}"
        )

    filename = f"{uuid.uuid4().hex}.wav"
    output_path = AUDIO_DIR / filename

    language_code = "hi" if language == "hi" else "en"

    tts.tts_to_file(
        text=text,
        file_path=str(output_path),
        speaker_wav=str(speaker_wav),
        language=language_code,
    )

    return f"/audio/{filename}"