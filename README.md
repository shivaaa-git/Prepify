<p align="center">
  <img src="assets/prepify-banner.jpg" alt="Prepify Banner" width="760" />
</p>

# Prepify

Interview preparation and study assistant built with FastAPI, React, ChromaDB, Vapi voice interviews, and Groq LLM quizzes.

## Features

### Voice Mock Interviews
- Real-time voice conversations with **Vapi**
- Questions adapted to target role, experience level, and difficulty
- Persistent transcripts and post-interview summaries

### PDF Study Notes & RAG Chat
- Upload study PDFs and query them via Retrieval-Augmented Generation
- Documents are chunked, embedded, and indexed in **ChromaDB**
- Multi-session chat history

### Resume & Notes Quizzes
- Generate multiple-choice quizzes from uploaded resumes or study notes
- Structured scoring and explanations via **Groq LLM**

### Progress Dashboard & Auth
- Activity streaks, feedback scores, and topic breakdowns
- Authentication with **Argon2** password hashing and **JWT** tokens

## Tech Stack

| Layer | Technology |
| :--- | :--- |
| **Frontend** | React, TypeScript, Vite, Tailwind CSS, Spline 3D |
| **Backend** | FastAPI, SQLAlchemy (async), Pydantic |
| **Database** | SQLite (local dev) / PostgreSQL (production) |
| **Vector Store** | ChromaDB |
| **LLM / Voice** | Groq LLM, Vapi, SentenceTransformers, LlamaIndex |

## Local Setup

### Prerequisites
- Python 3.10+
- Node.js 18+ and `npm`

### 1. Clone the Repository
```bash
git clone https://github.com/shivaaa-git/Prepify.git
cd Prepify
```

### 2. Backend Setup
```bash
python3 -m venv venv
source venv/bin/activate
pip install -r Backend/requirements.txt
cp Backend/.env.example Backend/.env
# Fill in GROQ_API_KEY, VAPI_PRIVATE_KEY, VAPI_PUBLIC_KEY, and SECRET_KEY
```

### 3. Start ChromaDB
```bash
chroma run --host 0.0.0.0 --port 8080 --path ./chroma_store
```

### 4. Start the Backend
```bash
cd Backend
uvicorn app.main:app --host 0.0.0.0 --port 8000 --reload
```

### 5. Start the Frontend
```bash
cd Frontend
npm install
npm run dev
```

- **Frontend:** http://localhost:5173
- **Backend API:** http://localhost:8000
- **Swagger Docs:** http://localhost:8000/docs

## Docker Setup

```bash
cp Backend/.env.example .env
# Fill in GROQ_API_KEY, VAPI_PRIVATE_KEY, VAPI_PUBLIC_KEY, and SECRET_KEY
docker-compose up --build
```

Starts PostgreSQL, ChromaDB, FastAPI Backend, and Nginx Frontend together.

## API Endpoints

| Method | Endpoint | Description |
| :--- | :--- | :--- |
| `POST` | `/api/v1/auth/register` | Create a new user account |
| `POST` | `/api/v1/auth/login` | Authenticate and obtain JWT token |
| `GET` | `/api/v1/notes/` | List uploaded PDFs & notes |
| `POST` | `/api/v1/notes/upload_notes` | Upload and index a PDF |
| `POST` | `/api/v1/notes/chat/{session_id}` | Chat with an indexed PDF session |
| `POST` | `/api/v1/interview/api/get-vapi-config` | Retrieve Vapi voice interview configuration |
| `POST` | `/api/v1/quiz/resume` | Generate MCQ quiz from resume |
| `POST` | `/api/v1/quiz/notes` | Generate MCQ quiz from study notes |
| `GET` | `/api/v1/dashboard/stats` | Fetch dashboard analytics & progress |

## License

MIT License. See [LICENSE](LICENSE).

## Contributors

- [Shiva Kumar](https://github.com/shivaaa-git)
- [Adi](https://github.com/Adiiii-i)
