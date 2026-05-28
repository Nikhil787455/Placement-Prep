# CareerCraft Architecture & API Design

## System Architecture

CareerCraft follows a **monolithic backend + decoupled frontend** architecture optimized for rapid development and scalability.

### High-Level Architecture Diagram

```
┌─────────────────────────────────────────────────────────────────┐
│                         Client Layer                             │
│  (Next.js Frontend - Browser, Mobile Web)                       │
└────────────────────────────┬────────────────────────────────────┘
                             │ HTTPS / JWT
                             ▼
┌─────────────────────────────────────────────────────────────────┐
│                      API Gateway Layer                           │
│  (FastAPI with CORS, Rate Limiting, Auth Middleware)           │
└────────────────────────────┬────────────────────────────────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
   ┌─────────────┐   ┌──────────────┐  ┌──────────────────┐
   │   Auth API  │   │ Content API  │  │ Execution Layer  │
   │ (JWT, Pass) │   │ (DSA, Lib)   │  │ (Code, Interview)│
   └─────────────┘   └──────────────┘  └──────────────────┘
        │                    │                    │
        └────────────────────┼────────────────────┘
                             │
                             ▼
                ┌─────────────────────────┐
                │  Service Layer          │
                │  - Resume Parser        │
                │  - Job Matcher          │
                │  - Interview Agent      │
                │  - Chatbot              │
                │  - Code Runner          │
                └─────────────────────────┘
                             │
                             ▼
                ┌─────────────────────────┐
                │  Database Layer         │
                │  (PostgreSQL + ORM)     │
                │  Models, Schemas, Repos │
                └─────────────────────────┘
                             │
        ┌────────────────────┼────────────────────┐
        │                    │                    │
        ▼                    ▼                    ▼
   ┌──────────┐      ┌──────────────┐   ┌──────────────┐
   │PostgreSQL│      │   File Store │   │ Vector DB    │
   │   DB     │      │   (Resumes)  │   │  (Future)    │
   └──────────┘      └──────────────┘   └──────────────┘
```

## API Design Principles

1. **RESTful Conventions**: Standard HTTP methods, consistent naming
2. **Versioning**: Ready for `/api/v2` path-based versioning
3. **Authentication**: JWT in `Authorization: Bearer <token>` header
4. **Error Handling**: Consistent error responses with status codes
5. **Pagination**: Ready for list endpoints with limit/offset
6. **Rate Limiting**: Middleware-ready (add via slowapi)

## Core API Routes

### Authentication Module (`/api/auth`)
```
POST   /auth/register           → Create account
POST   /auth/login              → Get JWT token
POST   /auth/forgot-password    → Send reset email
```

### User Module (`/api/users`)
```
GET    /users/me                → Get current user profile
PUT    /users/me                → Update profile (future)
```

### DSA Practice (`/api/dsa`)
```
GET    /dsa                     → List all questions (with filters)
GET    /dsa/{slug}              → Get question details with solution
POST   /dsa/{slug}/submit       → Submit solution (future)
GET    /dsa/{slug}/attempts     → Get user attempts (future)
```

### Subject Library (`/api/library`)
```
GET    /library                 → List all subjects
GET    /library/{subject}       → Get subject units (future)
GET    /library/{subject}/{unit}→ Get unit content (definitions, formulas, Q&A)
```

### Code Execution (`/api/code`)
```
POST   /code/run                → Execute code in sandbox
  Body: { language, code, stdin }
  Response: { stdout, stderr, exit_code }
```

### Resume Management (`/api/resume`)
```
POST   /resume/upload           → Upload resume for analysis
  Body: FormData { file, role }
  Response: { parsed_text, skills, score, suggestions }

GET    /resume/history          → Get all resumes for user
GET    /resume/{id}             → Get resume details (future)
```

### Interview Coaching (`/api/interview`)
```
POST   /interview/start         → Begin mock interview
  Body: { role }
  Response: { session_id, role, initial_question }

POST   /interview/turn          → Send answer, get next question
  Body: { session_id, candidate_response }
  Response: { next_question, follow_up }

POST   /interview/submit        → End interview & get feedback
  Body: { session_id, transcript }
  Response: { score, feedback, strengths, weaknesses, improvement_areas }

GET    /interview/sessions      → Get interview history (future)
```

### Job Matching (`/api/jobs`)
```
POST   /jobs                    → Get job recommendations
  Body: { role, resume_skills }
  Response: [{ title, company, match_score, reason }]

GET    /jobs/{id}               → Job details (future)
```

### Chatbot (`/api/chat`)
```
POST   /chat/ask                → Ask technical question
  Body: { query, user_id (optional) }
  Response: { query, response, sources }

GET    /chat/history            → Get chat history (future)
```

## Database Schema (Detailed)

### Users
```sql
CREATE TABLE users (
    id SERIAL PRIMARY KEY,
    name VARCHAR(120) NOT NULL,
    email VARCHAR(160) UNIQUE NOT NULL,
    hashed_password VARCHAR(255) NOT NULL,
    role VARCHAR(50) DEFAULT 'student',
    bio TEXT,
    created_at TIMESTAMP DEFAULT NOW(),
    updated_at TIMESTAMP DEFAULT NOW()
);
```

### DSA Questions
```sql
CREATE TABLE dsa_questions (
    id SERIAL PRIMARY KEY,
    slug VARCHAR(140) UNIQUE NOT NULL,
    title VARCHAR(220) NOT NULL,
    topic VARCHAR(80) NOT NULL,
    difficulty VARCHAR(30),
    statement TEXT NOT NULL,
    examples JSONB,  -- [{ input, output }]
    constraints TEXT,
    hints JSONB,     -- ["hint1", "hint2", ...]
    solution TEXT,
    sample_code TEXT,
    tags JSONB,      -- ["Arrays", "Greedy", ...]
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Subject Content
```sql
CREATE TABLE subject_content (
    id SERIAL PRIMARY KEY,
    subject VARCHAR(80),      -- DBMS, OS, Networks, DSA
    unit VARCHAR(140),        -- Normalization, Scheduling, TCP/IP, Hashing
    title VARCHAR(220),
    overview TEXT,
    topics JSONB,             -- ["Topic 1", "Topic 2", ...]
    definitions JSONB,        -- [{ term, definition }]
    formulas JSONB,           -- [{ name, formula }]
    interview_questions JSONB,-- [{ question, answer }]
    revision_notes TEXT,
    practice_prompts JSONB,
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Resume Uploads
```sql
CREATE TABLE resumes (
    id SERIAL PRIMARY KEY,
    user_id INTEGER FOREIGN KEY,
    file_name VARCHAR(255),
    file_type VARCHAR(50),    -- application/pdf, application/vnd.openxmlformats...
    uploaded_at TIMESTAMP DEFAULT NOW(),
    parsed_text TEXT,
    skills JSONB,             -- ["Python", "Java", ...]
    education JSONB,          -- ["BTech CS", ...]
    projects JSONB,           -- ["Project 1", ...]
    experience JSONB,         -- ["2 years SDE", ...]
    certifications JSONB,
    keywords JSONB,
    role_selected VARCHAR(120),
    score INTEGER,            -- 0-100 ATS/fit score
    suggestions JSONB         -- { strengths, weaknesses, missing_skills, roadmap, ats_tips }
);
```

### Interview Sessions
```sql
CREATE TABLE interview_sessions (
    id SERIAL PRIMARY KEY,
    user_id INTEGER FOREIGN KEY,
    role VARCHAR(120),        -- SDE, Frontend, Backend, etc.
    transcript JSONB,         -- [{ role: 'interviewer|candidate', text }]
    score INTEGER,            -- 0-100
    feedback TEXT,
    strengths JSONB,          -- { technical, communication, problem_solving }
    weaknesses JSONB,         -- { area, description }
    improvement_areas JSONB,  -- { next_steps, resources }
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Chat History
```sql
CREATE TABLE chat_history (
    id SERIAL PRIMARY KEY,
    user_id INTEGER FOREIGN KEY,
    query TEXT NOT NULL,
    response TEXT NOT NULL,
    sources JSONB,            -- [{ topic, url }]
    created_at TIMESTAMP DEFAULT NOW()
);
```

### Job Listings
```sql
CREATE TABLE job_listings (
    id SERIAL PRIMARY KEY,
    title VARCHAR(220),
    company VARCHAR(160),
    location VARCHAR(120),
    employment_type VARCHAR(80),   -- Full-time, Internship
    experience VARCHAR(80),        -- 0-2 years
    skills JSONB,                  -- ["Python", "React", ...]
    description TEXT,
    role VARCHAR(120),             -- SDE, Frontend, Backend, etc.
    posted_at TIMESTAMP DEFAULT NOW(),
    tags JSONB                     -- ["Backend", "Startup", ...]
);
```

## Service Layer Architecture

### Resume Parser Service
**Purpose**: Extract structured data from PDF/DOCX resumes

**Process**:
1. Extract text using pdfminer (PDF) or python-docx (DOCX)
2. Regex-based NLP to identify: skills, education, projects, experience, certifications
3. Match against role keywords using dictionary lookup
4. Calculate fit score based on overlap and missing skills
5. Generate suggestions (strengths, weaknesses, roadmap, ATS tips)

**Future**: LLM-based extraction with entity recognition

### Code Runner Service
**Purpose**: Safely execute user code in isolation

**Supported Languages**: Python, Java, C

**Architecture**:
1. Write code to temporary directory
2. Compile (for Java/C)
3. Run with timeout (8 seconds)
4. Capture stdout/stderr
5. Clean up temp files

**Future**: Docker containerization for true sandboxing

### Interview Agent Service
**Purpose**: Simulate realistic technical interviews

**Flow**:
1. Plan interview: Select 5-8 questions based on role
2. Ask question, get candidate response
3. Score response based on length, keywords, clarity
4. Generate follow-up questions
5. Calculate overall score and feedback

**Future**: LLM-based follow-ups and deeper evaluation

### Job Matcher Service
**Purpose**: Recommend relevant jobs based on resume

**Algorithm**:
1. Load job bank
2. For each job, calculate skill overlap with resume
3. Bonus for role match, location, experience level
4. Rank by match score
5. Provide "why this fits" and "improve fit" explanations

**Score Formula**: `40 + (overlap_count × 12) - (gaps × 3)`

### Chatbot Service
**Purpose**: Answer technical questions with grounded responses

**Knowledge Base**: DSA, DBMS, OS, Networks topics

**Response Flow**:
1. Parse query (lowercase, normalize)
2. Match against knowledge base entries
3. Return answer + sources
4. Log query for future improvement

**Future**: RAG with vector embeddings, LLM fallback

## Security & Authentication

### JWT Token Structure
```json
{
  "user_id": 123,
  "email": "student@example.com",
  "role": "student",
  "exp": 1234567890
}
```

### Password Security
- Bcrypt hashing with salt rounds: 12
- Minimum 8 characters (enforced at registration)
- Secure password reset via email token (future)

### CORS Configuration
```python
allow_origins = ["http://localhost:3000", "https://careercraft.com"]
allow_methods = ["*"]
allow_headers = ["*"]
allow_credentials = True
```

## Performance Optimizations

1. **Database Indexing**: Indexes on email, slug, user_id, topic
2. **Caching**: Redis-ready for DSA questions, jobs (add with cachetools)
3. **Pagination**: 20 items per page default for lists
4. **Lazy Loading**: Frontend components load data on demand
5. **Code Execution Timeout**: 8 seconds max per request
6. **File Upload Limits**: 5MB max resume size

## Scalability Path

**Phase 1 (Current)**: Single FastAPI instance + SQLite/PostgreSQL

**Phase 2**: Add Redis for caching, implement pagination fully

**Phase 3**: Microservices split (auth, content, execution, ai)

**Phase 4**: Kubernetes deployment, multi-region, CDN for frontend

## Testing Strategy

**Unit Tests**: Service layer (resume_parser, job_matcher, interview_agent)

**Integration Tests**: API endpoints with test database

**E2E Tests**: Cypress for critical user flows (auth, practice, interview)

**Load Testing**: Locust for code execution and concurrent requests

## Error Handling

All endpoints return standardized error responses:

```json
{
  "detail": "Error message",
  "status_code": 400,
  "timestamp": "2024-04-27T10:30:00Z"
}
```

**Status Codes**:
- 200: Success
- 201: Created
- 400: Bad Request
- 401: Unauthorized
- 403: Forbidden
- 404: Not Found
- 500: Server Error

## Future Enhancements

1. **Real-time Chat**: WebSocket support for live interviews
2. **Video Integration**: Webcam for face-to-face interview feel
3. **Analytics Dashboard**: Admin panel for user progress, engagement metrics
4. **Advanced Job Matching**: Skills graph, role-specific recommendations
5. **Collaborative Features**: Peer review of solutions, discussion forums
6. **Mobile App**: React Native for iOS/Android
7. **Offline Mode**: Service workers for offline DSA practice
8. **Gamification**: Badges, leaderboards, streaks
9. **LLM Integration**: GPT-4 for smarter feedback
10. **Multi-language**: Support for Hindi, Tamil, Telugu, etc.

---

**Last Updated**: April 27, 2026
**Version**: 1.0.0
