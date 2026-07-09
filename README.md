# Session AI Assistant

A local AI session assistant built using React, FastAPI, Ollama, and Coqui XTTS v2.

## Features

- Browse saved sessions
- Summarise sessions
- Ask questions about sessions
- Generate action items and key decisions
- English and Hindi answers
- Male and female voice selection
- Text answer appears first
- Audio generates in the background

## Tech Stack

- Frontend: React + Vite + Tailwind CSS
- Backend: FastAPI
- LLM: Ollama `qwen2.5:1.5b`
- TTS: Coqui XTTS v2

## Requirements

- Python 3.10+
- Node.js 18+
- Ollama
- FFmpeg
- Internet connection for first model download

## Ubuntu Installation

```bash
sudo apt update
sudo apt install -y python3 python3-venv python3-pip git ffmpeg build-essential curl

curl -fsSL https://deb.nodesource.com/setup_20.x | sudo -E bash -
sudo apt install -y nodejs

curl -fsSL https://ollama.com/install.sh | sh





conda create -n session-ai python=3.10 -y
conda activate session-ai

cd YOUR_REPOSITORY_NAME/backend

pip install --upgrade pip

# Install CUDA-enabled PyTorch
pip install torch==2.5.1 torchaudio==2.5.1 --index-url https://download.pytorch.org/whl/cu121

# Install backend packages
pip install fastapi "uvicorn[standard]" requests pydantic python-multipart
pip install TTS transformers==4.33.0 tokenizers==0.13.3

mkdir -p speaker_wavs generated_audio

python -c "import torch; print('CUDA available:', torch.cuda.is_available()); print('GPU:', torch.cuda.get_device_name(0) if torch.cuda.is_available() else 'NOT FOUND')"
exprcted:CUDA available: True
GPU: NVIDIA ...

Then in:

backend/services/tts_service.py

replace:

tts = TTS(MODEL_NAME, gpu=False)

with:

import torch

USE_GPU = torch.cuda.is_available()

print("XTTS device:", "GPU" if USE_GPU else "CPU")

tts = TTS(MODEL_NAME, gpu=USE_GPU)

Run the backend:

conda activate session-ai
cd YOUR_REPOSITORY_NAME/backend
uvicorn main:app --reload --port 8000

Use three terminals:

Terminal 1: ollama serve
Terminal 2: conda activate session-ai → backend → uvicorn main:app --reload --port 8000
Terminal 3: frontend → npm install → npm run dev
















Download and Run Ollama

Terminal 1:
ollama serve

Terminal 2:
ollama pull qwen2.5:1.5b

Clone Project
git clone https://github.com/YOUR_USERNAME/YOUR_REPOSITORY.git
cd YOUR_REPOSITORY
Backend Setup
cd backend

python3 -m venv session-ai-env
source session-ai-env/bin/activate

pip install --upgrade pip
pip install fastapi "uvicorn[standard]" requests pydantic python-multipart
pip install TTS transformers==4.33.0 tokenizers==0.13.3
pip install torch==2.5.1 torchaudio==2.5.1 --index-url https://download.pytorch.org/whl/cpu

mkdir -p speaker_wavs generated_audio
Voice Files

Add these files inside:

backend/speaker_wavs/
hindi_male.wav
hindi_female.wav

Use clean mono WAV files, 8–15 seconds long, with speaker permission.

The same Hindi male/female reference files are used for English output too.

Start Backend
cd backend
source session-ai-env/bin/activate
uvicorn main:app --reload --port 8000

Backend runs at:

http://localhost:8000
Start Frontend

Open another terminal:

cd frontend
npm install
npm run dev

Open:

http://localhost:5173
How It Works
Frontend → FastAPI → Ollama generates text
Frontend shows text immediately
FastAPI runs XTTS in background
Frontend polls for audio
Audio player appears when ready
GPU Support

Check GPU:

python3 -c "import torch; print(torch.cuda.is_available())"

If it prints True, open:

backend/services/tts_service.py

Change:

tts = TTS(MODEL_NAME, gpu=False)

to:

tts = TTS(MODEL_NAME, gpu=True)
Troubleshooting
Ollama error
ollama serve
ollama pull qwen2.5:1.5b
Missing voice files

Add:

backend/speaker_wavs/hindi_male.wav
backend/speaker_wavs/hindi_female.wav
Audio is slow

XTTS on CPU is slow. Text should appear first and audio will appear later.

Important

Do not upload these to GitHub:

session-ai-env/
frontend/node_modules/
backend/generated_audio/
backend/speaker_wavs/*.wav
