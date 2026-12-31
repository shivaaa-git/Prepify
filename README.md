<p align="center">
  <img src="assets/prepify-banner.jpg" alt="Prepify Banner" width="760" />
</p>

# Prepify

Study workspace combining PDF RAG chat, resume/note MCQ generation, voice screening sessions, and activity tracking across a React + TypeScript frontend and an async FastAPI backend.

## Architecture Notes

- **PDF Storage & ChromaDB Recovery (`Backend/app/api/v1/endpoints/notes.py`):** Uploaded PDFs are split with LlamaIndex `SentenceSplitter`, embedded with `all-MiniLM-L6-v2`, indexed into ChromaDB, and stored as binary blobs inside SQLAlchemy (`PDFData`). If the ephemeral ChromaDB volume resets, `ensure_pdf_in_chroma()` automatically rebuilds vectors from the stored SQL blobs before answering a chat turn.
- **Quiz & Chat LLM Calls (`Backend/app/llm.py`):** Streams chat completions and structured JSON quizzes (`QuizOutput`) via Groq's OpenAI-compatible endpoint (`llama-3.3-70b-versatile`).
- **Voice Screening (`Backend/app/api/v1/endpoints/interview.py`):** Builds per-request assistant overrides for Vapi (`VAPI_ASSISTANT_ID`, `VAPI_PRIVATE_KEY`) and writes final webhook transcripts under `transcripts/`.
- **Auth & Persistence (`Backend/app/core/security.py`):** Argon2 password hashing + HS256 JWT tokens backed by async SQLAlchemy (SQLite locally, PostgreSQL in Docker).

Known constraints: `Backend` expects a reachable ChromaDB server on `chroma_host:chroma_port` (`8080` by default) for `/notes` and `/quiz` routes, though `/auth` and `/dashboard` still start when ChromaDB is offline.

## Local Development

```bash
git clone https://github.com/shivaaa-git/Prepify.git
cd Prepify

python3 -m venv .venv
source .venv/bin/activate
pip install -r Backend/requirements.txt

cp Backend/.env.example Backend/.env
# Required keys: GROQ_API_KEY, SECRET_KEY, VAPI_ASSISTANT_ID, VAPI_PRIVATE_KEY, VAPI_PUBLIC_KEY
```

Run ChromaDB, FastAPI, and Vite in separate terminals:

```bash
chroma run --host 0.0.0.0 --port 8080 --path ./chroma_store
cd Backend && uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
cd Frontend && npm install && npm run dev
```

Or boot Postgres, ChromaDB, Backend, and Nginx together via Docker Compose (`docker-compose.yml` reads `.env` at the repo root):

```bash
cp Backend/.env.example .env
docker-compose up --build
```

Built with [Adi](https://github.com/Adiiii-i). Distributed under the [MIT License](LICENSE).
