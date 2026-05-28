# CareerCraft API Reference

## Base URL
```
Development: http://localhost:8000
Production: https://api.careercraft.com
```

## Authentication
All protected endpoints require JWT token in header:
```
Authorization: Bearer <your_jwt_token>
```

---

## Authentication Endpoints (`/api/auth`)

### POST `/auth/register`
Create a new user account.

**Request**:
```json
{
  "name": "John Doe",
  "email": "john@example.com",
  "password": "password123"
}
```

**Response** (201):
```json
{
  "user_id": 1,
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Error** (400):
```json
{
  "detail": "Email already registered"
}
```

---

### POST `/auth/login`
Authenticate and get JWT token.

**Request**:
```json
{
  "email": "john@example.com",
  "password": "password123"
}
```

**Response** (200):
```json
{
  "user_id": 1,
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

**Error** (401):
```json
{
  "detail": "Invalid credentials"
}
```

---

### POST `/auth/forgot-password`
Request password reset.

**Request**:
```json
{
  "email": "john@example.com"
}
```

**Response** (200):
```json
{
  "message": "Password reset email sent"
}
```

---

## User Endpoints (`/api/users`)

### GET `/users/me` ⚠️ *Protected*
Get current logged-in user profile.

**Headers**: 
```
Authorization: Bearer <token>
```

**Response** (200):
```json
{
  "id": 1,
  "name": "John Doe",
  "email": "john@example.com",
  "role": "student",
  "bio": "Passionate about coding"
}
```

---

## DSA Practice Endpoints (`/api/dsa`)

### GET `/dsa`
List all DSA questions with optional filtering.

**Query Parameters**:
- `topic` (optional): Filter by topic (e.g., "Arrays", "Trees")
- `difficulty` (optional): "Easy", "Medium", "Hard"
- `limit` (optional): Number of results (default: 20)
- `offset` (optional): Pagination offset (default: 0)

**Request**:
```bash
GET /dsa?topic=Arrays&difficulty=Medium&limit=10
```

**Response** (200):
```json
{
  "total": 150,
  "items": [
    {
      "id": 1,
      "slug": "two-sum",
      "title": "Two Sum",
      "topic": "Arrays",
      "difficulty": "Easy",
      "tags": ["Arrays", "HashTable"]
    },
    {
      "id": 2,
      "slug": "reverse-string",
      "title": "Reverse String",
      "topic": "Strings",
      "difficulty": "Easy",
      "tags": ["Strings"]
    }
  ]
}
```

---

### GET `/dsa/{slug}`
Get detailed question with solution and examples.

**Path Parameter**:
- `slug`: URL-friendly question identifier (e.g., "two-sum")

**Request**:
```bash
GET /dsa/two-sum
```

**Response** (200):
```json
{
  "id": 1,
  "slug": "two-sum",
  "title": "Two Sum",
  "topic": "Arrays",
  "difficulty": "Easy",
  "statement": "Given an array of integers and a target, find two numbers that add up to target.",
  "examples": [
    {
      "input": "[2, 7, 11, 15], target=9",
      "output": "[2, 7]"
    }
  ],
  "constraints": "1 <= len(nums) <= 10^4, -10^9 <= num <= 10^9",
  "hints": [
    "Use a hash set to track seen numbers",
    "For each number, check if target-number exists"
  ],
  "solution": "Use two-pointer or hash set approach",
  "sample_code": "def twoSum(arr, target):\n    seen = set()\n    for num in arr:\n        if target - num in seen:\n            return [num, target - num]\n        seen.add(num)",
  "tags": ["Arrays", "HashTable", "Two Pointers"]
}
```

**Error** (404):
```json
{
  "detail": "Question not found"
}
```

---

## Subject Library Endpoints (`/api/library`)

### GET `/library`
List all subjects and their units.

**Response** (200):
```json
{
  "subjects": [
    {
      "name": "DBMS",
      "units": ["Normalization", "Transactions", "Indexing"]
    },
    {
      "name": "Operating Systems",
      "units": ["Scheduling", "Deadlock", "Memory Management"]
    }
  ]
}
```

---

### GET `/library/{subject}/{unit}`
Get complete unit content.

**Path Parameters**:
- `subject`: Subject name (e.g., "DBMS", "OS", "Networks", "DSA")
- `unit`: Unit name (e.g., "Normalization", "Scheduling")

**Request**:
```bash
GET /library/DBMS/Normalization
```

**Response** (200):
```json
{
  "subject": "DBMS",
  "unit": "Normalization",
  "title": "Database Normalization & Normal Forms",
  "overview": "Complete guide to database normalization for optimal schema design.",
  "topics": ["1NF", "2NF", "3NF", "BCNF", "Denormalization"],
  "definitions": [
    {
      "term": "First Normal Form (1NF)",
      "definition": "Relation contains only atomic values..."
    }
  ],
  "formulas": [
    {
      "name": "Functional Dependency",
      "formula": "If X → Y, then Y is functionally dependent on X"
    }
  ],
  "interview_questions": [
    {
      "question": "Explain BCNF and how it differs from 3NF",
      "answer": "BCNF is stricter... (detailed answer)"
    }
  ],
  "revision_notes": "Key points to remember for exams...",
  "practice_prompts": [
    "Design a normalized schema for an e-commerce system",
    "Identify anomalies in a given schema"
  ]
}
```

---

## Code Execution Endpoints (`/api/code`)

### POST `/code/run`
Execute code in a safe sandbox.

**Request**:
```json
{
  "language": "python",
  "code": "print('Hello, World!')",
  "stdin": ""
}
```

**Supported Languages**: `python`, `java`, `c`

**Response** (200):
```json
{
  "stdout": "Hello, World!\n",
  "stderr": "",
  "exit_code": 0
}
```

**Timeout Error** (408):
```json
{
  "detail": "Code execution exceeded 8 second timeout"
}
```

**Compilation Error** (400):
```json
{
  "detail": "error: expected ';' before 'main'"
}
```

---

## Resume Analysis Endpoints (`/api/resume`)

### POST `/resume/upload` ⚠️ *Protected*
Upload and analyze resume.

**Headers**: 
```
Authorization: Bearer <token>
Content-Type: multipart/form-data
```

**Body**:
- `file`: Resume file (PDF, DOCX, or TXT)
- `role`: Target role (e.g., "SDE", "Frontend Engineer", "Data Analyst")

**Response** (201):
```json
{
  "id": 5,
  "file_name": "john_doe_resume.pdf",
  "role_selected": "SDE",
  "score": 78,
  "parsed_text": "John Doe\nSoftware Engineer with 5 years experience...",
  "skills": ["Python", "Java", "Docker", "AWS", "Django"],
  "education": ["BTech in Computer Science"],
  "experience": ["Senior SDE at TechCorp (2 years)", "SDE at StartupXYZ (3 years)"],
  "projects": ["Built microservices platform", "Led API redesign"],
  "suggestions": {
    "strengths": ["Strong technical background", "Good project experience"],
    "weaknesses": ["Missing cloud certifications", "Limited leadership examples"],
    "missing_skills": ["Kubernetes", "Machine Learning"],
    "roadmap": ["Get AWS Solution Architect certification", "Learn Kubernetes"],
    "ats_tips": ["Add more technical keywords", "Use action verbs"]
  }
}
```

**Error** (400):
```json
{
  "detail": "File type not supported. Use PDF, DOCX, or TXT"
}
```

---

### GET `/resume/history` ⚠️ *Protected*
Get all previous resume uploads for user.

**Headers**: 
```
Authorization: Bearer <token>
```

**Response** (200):
```json
{
  "total": 3,
  "resumes": [
    {
      "id": 5,
      "file_name": "john_doe_resume.pdf",
      "role_selected": "SDE",
      "score": 78,
      "uploaded_at": "2024-04-27T10:30:00"
    }
  ]
}
```

---

## Interview Coaching Endpoints (`/api/interview`)

### POST `/interview/start` ⚠️ *Protected*
Begin a mock interview session.

**Headers**: 
```
Authorization: Bearer <token>
```

**Request**:
```json
{
  "role": "Backend Engineer"
}
```

**Available Roles**: SDE, Frontend Engineer, Backend Engineer, Data Analyst, ML Engineer, Full Stack, DevOps

**Response** (201):
```json
{
  "session_id": "sess_abc123",
  "role": "Backend Engineer",
  "status": "active",
  "initial_question": "Tell me about your experience designing scalable systems."
}
```

---

### POST `/interview/turn` ⚠️ *Protected*
Send candidate response and get next question.

**Headers**: 
```
Authorization: Bearer <token>
```

**Request**:
```json
{
  "session_id": "sess_abc123",
  "candidate_response": "I have designed systems handling 1M+ requests daily using microservices..."
}
```

**Response** (200):
```json
{
  "session_id": "sess_abc123",
  "question_number": 2,
  "next_question": "How do you handle database scaling in such systems?",
  "feedback_on_last": "Good technical depth, could add more specifics about trade-offs."
}
```

---

### POST `/interview/submit` ⚠️ *Protected*
End interview and get comprehensive feedback.

**Headers**: 
```
Authorization: Bearer <token>
```

**Request**:
```json
{
  "session_id": "sess_abc123",
  "transcript": [
    {
      "role": "interviewer",
      "text": "Tell me about your experience..."
    },
    {
      "role": "candidate",
      "text": "I have 5 years of experience..."
    }
  ]
}
```

**Response** (200):
```json
{
  "session_id": "sess_abc123",
  "role": "Backend Engineer",
  "score": 72,
  "feedback": "Strong technical foundation with good system design knowledge.",
  "strengths": {
    "technical_knowledge": "Excellent understanding of scalability",
    "communication": "Clear and structured responses",
    "problem_solving": "Good approach to trade-offs"
  },
  "weaknesses": {
    "depth": "Could dive deeper into implementation details",
    "examples": "Need more real-world examples"
  },
  "improvement_areas": {
    "next_steps": ["Study distributed systems", "Practice coding under pressure"],
    "resources": ["'Designing Data-Intensive Applications' book", "LeetCode hard problems"]
  }
}
```

---

## Job Matching Endpoints (`/api/jobs`)

### POST `/jobs`
Get personalized job recommendations.

**Request**:
```json
{
  "role": "Backend Engineer",
  "resume_skills": ["Python", "Java", "PostgreSQL", "Docker", "AWS"]
}
```

**Response** (200):
```json
{
  "total": 3,
  "recommendations": [
    {
      "id": 1,
      "title": "Senior Backend Engineer",
      "company": "TechCorp",
      "location": "Bangalore",
      "employment_type": "Full-time",
      "experience_required": "3-5 years",
      "match_score": 85,
      "why_it_fits": "Strong match on Python, Java, and cloud infrastructure skills",
      "improve_fit": "Add Kubernetes experience, contribute to open source projects"
    },
    {
      "id": 2,
      "title": "Full Stack Developer",
      "company": "StartupXYZ",
      "location": "Remote",
      "employment_type": "Full-time",
      "experience_required": "2-3 years",
      "match_score": 72,
      "why_it_fits": "Backend skills are strong, would need to learn frontend",
      "improve_fit": "Learn React or Vue.js, build full-stack projects"
    }
  ]
}
```

---

## Chatbot Endpoints (`/api/chat`)

### POST `/chat/ask`
Ask technical questions and get grounded answers.

**Request**:
```json
{
  "query": "What is dynamic programming and give an example?"
}
```

**Response** (200):
```json
{
  "query": "What is dynamic programming and give an example?",
  "response": "Dynamic Programming (DP) is an optimization technique used to solve problems with overlapping subproblems by storing (memoizing) results...",
  "sources": [
    {
      "topic": "DSA",
      "reference": "DP - Fibonacci Sequence"
    },
    {
      "topic": "Algorithms",
      "reference": "Optimal Substructure"
    }
  ]
}
```

---

## Database History Endpoint (`/api/history`)

### GET `/history/` Protected
Show the signed-in user's saved database records across resume uploads, mock interviews, and chatbot questions.

**Headers**:
```
Authorization: Bearer <jwt_token>
```

**Response** (200):
```json
{
  "user": {
    "id": 1,
    "name": "Asha Kumar",
    "email": "asha@example.com",
    "role": "student"
  },
  "tables": {
    "users": 1,
    "resumes": 2,
    "interview_sessions": 1,
    "chat_history": 4
  },
  "resumes": [],
  "interviews": [],
  "chats": []
}
```

The frontend view for this data is available at `/database`.

---

## Status Codes Reference

| Code | Meaning | Example |
|------|---------|---------|
| 200 | OK | Request successful |
| 201 | Created | User registered, resume uploaded |
| 400 | Bad Request | Invalid email format |
| 401 | Unauthorized | Missing or expired token |
| 403 | Forbidden | No permission for resource |
| 404 | Not Found | Question not found |
| 408 | Timeout | Code execution took too long |
| 500 | Server Error | Internal server error |

---

## Rate Limiting

- **Code Execution**: 10 requests per minute per user
- **Resume Upload**: 5 requests per hour per user
- **Interview**: 1 active session per user
- **General API**: 100 requests per minute per IP

---

## Error Response Format

All errors follow this format:

```json
{
  "detail": "Human-readable error message",
  "status_code": 400,
  "timestamp": "2024-04-27T10:30:00Z"
}
```

---

## Pagination

List endpoints support pagination:

```bash
GET /api/dsa?limit=10&offset=20
```

**Response**:
```json
{
  "total": 150,
  "limit": 10,
  "offset": 20,
  "items": [...]
}
```

---

## Sorting (Future)

```bash
GET /dsa?sort=difficulty:asc&sort=created_at:desc
```

---

## Testing Endpoints

### Swagger UI
```
http://localhost:8000/docs
```

### ReDoc
```
http://localhost:8000/redoc
```

Both provide interactive documentation with "Try it out" functionality.

---

**Last Updated**: April 27, 2024
**Version**: 1.0.0
**Status**: Production Ready
