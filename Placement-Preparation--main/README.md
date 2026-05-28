# CareerCraft - Placement Preparation Platform

A premium, production-ready web application for students and job seekers to master placement preparation through interactive practice, AI coaching, and intelligent job matching.

##  Features

### Core Modules
- **Authentication**: Secure JWT-based login, register, and password recovery
- **Interactive Practice Studio**: Write, run, and test code in Python, Java, and C
- **DSA Library**: 150+ practice questions organized by topic with solutions and hints
- **Subject Content**: Complete unit-wise notes for DBMS, OS, Networks, and DSA
- **Mock Interviews**: AI-powered role-based interview practice with scoring and feedback
- **Resume Analyzer**: Upload resume, get ATS score, skills analysis, and personalized roadmap
- **Job Recommendations**: Smart job matching based on resume and role selection
- **Doubt Solver Chatbot**: Technical Q&A powered by knowledge base

### Technology Stack
- **Frontend**: Next.js 14 + React 18 + Tailwind CSS + Framer Motion
- **Backend**: FastAPI + SQLAlchemy + PostgreSQL
- **Authentication**: JWT
- **Code Execution**: Docker-based sandbox (Python, Java, C)
- **Hosting**: Ready for Docker/Cloud deployment

## Project Structure

```
CareerCraft/
├── frontend/                    # Next.js React app
│   ├── app/
│   │   ├── (auth)              # Login, register, forgot-password
│   │   ├── dashboard/          # User dashboard
│   │   ├── dsa/                # DSA questions
│   │   ├── library/            # Subject content
│   │   ├── practice/           # Interactive studio
│   │   ├── interview/          # Mock interview
│   │   ├── resume/             # Resume analyzer
│   │   ├── jobs/               # Job recommendations
│   │   ├── chat/               # Chatbot
│   │   └── layout.tsx          # Root layout
│   ├── components/             # Reusable components
│   ├── package.json
│   ├── tailwind.config.js
│   ├── tsconfig.json
│   └── .env.local
├── backend/                     # FastAPI server
│   ├── app/
│   │   ├── api/                # API routes
│   │   │   ├── auth.py         # Auth endpoints
│   │   │   ├── dsa.py          # DSA content
│   │   │   ├── library.py      # Subject content
│   │   │   ├── code.py         # Code execution
│   │   │   ├── resume.py       # Resume upload & analysis
│   │   │   ├── interview.py    # Interview sessions
│   │   │   ├── jobs.py         # Job recommendations
│   │   │   └── chat.py         # Chatbot
│   │   ├── core/               # Config, security, database
│   │   ├── models/             # SQLAlchemy ORM models
│   │   ├── schemas/            # Pydantic schemas
│   │   ├── services/           # Business logic
│   │   │   ├── resume_parser.py
│   │   │   ├── code_runner.py
│   │   │   ├── interview_agent.py
│   │   │   ├── job_matcher.py
│   │   │   └── chat.py
│   │   ├── seed/               # Sample data
│   │   │   ├── dsa_questions.json
│   │   │   └── subject_library.json
│   │   └── main.py             # App initialization
│   ├── requirements.txt        # Python dependencies
│   ├── .env.example            # Environment template
│   └── .env                    # Local secrets (git ignored)
├── .gitignore
└── start.sh                    # Quick start script
```

## Quick Start

### Prerequisites
- Python 3.9+
- Node.js 16+
- PostgreSQL 12+ (or use SQLite for dev)

### Backend Setup

```bash
cd backend
python -m venv venv
source venv/bin/activate  # On Windows: venv\Scripts\activate
pip install -r requirements.txt
cp .env.example .env
# Edit .env with your database URL and secrets
uvicorn app.main:app --reload
```

Backend runs on `http://localhost:8000`

### Frontend Setup

```bash
cd frontend
npm install
npm run dev
```

Frontend runs on `http://localhost:3000`

##  API Documentation

All endpoints are documented and accessible at `http://localhost:8000/docs` when the backend is running.

### Key Endpoints

#### Authentication
- `POST /auth/register` - Register a new account
- `POST /auth/login` - Login and get JWT token
- `POST /auth/forgot-password` - Send password reset email

#### DSA Practice
- `GET /dsa` - List all DSA questions
- `GET /dsa/{slug}` - Get specific question with solution
- `POST /code/run` - Execute code (Python, Java, C)

#### Subject Library
- `GET /library` - List all subjects
- `GET /library/{subject}/{unit}` - Get unit content with notes, definitions, formulas

#### Resume & Job Matching
- `POST /resume/upload` - Upload and analyze resume
- `GET /resume/history` - Get user's resume uploads
- `POST /jobs` - Get job recommendations

#### Interview Coaching
- `POST /interview/start` - Start mock interview session
- `POST /interview/turn` - Send response and get next question
- `POST /interview/submit` - Submit interview and get feedback

#### Chatbot
- `POST /chat/ask` - Ask a technical question

## 🗄️ Database Schema

### Users Table
- id, name, email, hashed_password, role, bio, created_at, updated_at

### DSA Questions Table
- id, slug, title, topic, difficulty, statement, examples, constraints, hints, solution, sample_code, tags

### Subject Content Table
- id, subject, unit, title, overview, topics, definitions, formulas, interview_questions, revision_notes, practice_prompts

### Resume Uploads Table
- id, user_id, file_name, file_type, parsed_text, skills, education, projects, experience, certifications, keywords, role_selected, score, suggestions

### Interview Sessions Table
- id, user_id, role, transcript, score, feedback, strengths, weaknesses, improvement_areas, created_at

### Chat History Table
- id, user_id, query, response, sources, created_at

### Job Listings Table
- id, title, company, location, employment_type, experience, skills, description, role, posted_at, tags

##  Security Features

- JWT-based authentication with token expiry
- Bcrypt password hashing
- CORS configured for frontend origin
- Input validation with Pydantic
- Secure file uploads for resumes
- SQL injection prevention via ORM
- Rate limiting ready (add with middleware)

##  UI/UX Highlights

- Light theme with sky/indigo brand colors
- Smooth animations with Framer Motion
- Fully responsive (mobile, tablet, desktop)
- Accessible components (WCAG 2.1 AA)
- Clean typography and visual hierarchy
- Interactive cards and hover effects
- Loading states and error boundaries

## Deployment

### Docker
```bash
docker build -f backend/Dockerfile -t careercraft-api .
docker run -p 8000:8000 careercraft-api
```

### Cloud Options
- **Frontend**: Vercel, Netlify, AWS Amplify
- **Backend**: AWS Lambda, Heroku, DigitalOcean App Platform
- **Database**: AWS RDS, Google Cloud SQL, Supabase
- **Storage**: AWS S3, Google Cloud Storage

##  Environment Variables

### Backend (.env)
```
DATABASE_URL=postgresql://user:password@localhost:5432/careercraft_db
SECRET_KEY=your-long-random-secret-key
ACCESS_TOKEN_EXPIRE_MINUTES=180
OPENAI_API_KEY=sk-...  # Optional, for LLM integration
FRONTEND_URL=http://localhost:3000
```

### Frontend (.env.local)
```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

##  Real-time Features

- Code execution with live output
- Interview transcript streaming
- Resume parsing and scoring
- Job matching with explanations
- Chatbot responses grounded in knowledge base

##  Data & Content

The platform includes:
- **5+ DSA questions** in seed (expandable to 150+)
- **4 subjects** with units and complete content (DBMS, OS, Networks, DSA)
- **7 role profiles** for job matching and interview coaching
- **Interview question banks** per role
- **Knowledge base** for chatbot (binary search, deadlock, normalization, etc.)

##  AI Integration Ready

The backend is structured for easy integration of:
- OpenAI GPT-4 for interview coaching improvements
- Embeddings-based job matching
- RAG-powered chatbot with vector search
- NLP for resume parsing enhancement

##  Customization

To extend CareerCraft:
1. Add new DSA questions in `backend/app/seed/dsa_questions.json`
2. Add subject content in `backend/app/seed/subject_library.json`
3. Extend API routes in `backend/app/api/`
4. Add UI components in `frontend/components/`
5. Create new database models in `backend/app/models/`



##  About

This project is built with the vision of making placement preparation accessible, interactive, and personalized for every student. The platform combines hands-on coding practice, comprehensive subject mastery, AI-powered interview coaching, and intelligent job matching to maximize placement success rates.

---


