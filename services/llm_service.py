import httpx

OLLAMA_URL = "http://localhost:11434/api/generate"
MODEL_NAME = "qwen2.5:1.5b"  # CPU-friendly default. Alternative: "gemma3:1b"

PROMPT_TEMPLATE = """You are a helpful session assistant. Answer only using the provided session transcript.
If the user asks for a summary, produce:
1. Short overview
2. Important discussion points
3. Decisions made
4. Action items
5.If responding in Hindi, write only Hindi in Devanagari script.
Do not mix English words unless absolutely necessary.
Keep the response concise and clear.

Respond in the requested language: {language}.

Session transcript:
{transcript}

User question:
{question}
"""


async def generate_answer(transcript: str, question: str, language: str = "en") -> str:
    lang_label = "Hindi" if language == "hi" else "English"
    prompt = PROMPT_TEMPLATE.format(
        language=lang_label, transcript=transcript, question=question
    )

    payload = {
        "model": MODEL_NAME,
        "prompt": prompt,
        "stream": False,
    }

    async with httpx.AsyncClient(timeout=120.0) as client:
        resp = await client.post(OLLAMA_URL, json=payload)
        resp.raise_for_status()
        data = resp.json()
        return data.get("response", "").strip()
