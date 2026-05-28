# CareerCraft Developer Setup Guide

This guide helps developers set up their local development environment for contributing to CareerCraft.

---

## Prerequisites

### Required
- **Git**: `brew install git` (macOS) or already installed
- **Python 3.10+**: `brew install python@3.11` (macOS)
- **Node.js 18+**: `brew install node` (macOS)
- **PostgreSQL 13+** (optional, SQLite works for dev): `brew install postgresql`
- **VS Code**: Recommended editor with extensions

### Recommended VS Code Extensions
```
- Python (Microsoft) - Pylint, type checking, debugging
- Pylance - Advanced Python analysis
- Prettier - Code formatter
- ESLint - JavaScript linting
- Thunder Client - API testing (alternative to Postman)
- GitLens - Git integration
- Docker - Container support
- REST Client - Test APIs directly from VS Code
```

---

## Initial Setup (15 minutes)

### 1. Clone Repository

```bash
git clone https://github.com/yourname/careercraft.git
cd careercraft
```

### 2. Backend Setup

```bash
# Create virtual environment
python3 -m venv backend_venv
source backend_venv/bin/activate

# Install dependencies
pip install -r backend/requirements.txt

# Create .env file
cp backend/.env.example backend/.env
```

**Edit `backend/.env`**:
```
DATABASE_URL=sqlite:///./careercraft.db
SECRET_KEY=dev-secret-key-change-for-production
ACCESS_TOKEN_EXPIRE_MINUTES=480
FRONTEND_URL=http://localhost:3000
```

### 3. Frontend Setup

```bash
cd frontend
npm install
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local
cd ..
```

### 4. Start Development Servers

```bash
# Terminal 1: Backend
source backend_venv/bin/activate
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Terminal 2: Frontend
cd frontend
npm run dev
```

**Verify**:
- Backend: `http://localhost:8000` (should show {"message": "Welcome to CareerCraft API"})
- API Docs: `http://localhost:8000/docs`
- Frontend: `http://localhost:3000`

---

## Project Structure Understanding

```
careercraft/
├── backend/                 # FastAPI application
│   ├── app/
│   │   ├── api/            # API routes (split by feature)
│   │   │   ├── auth.py     # Authentication endpoints
│   │   │   ├── dsa.py      # DSA questions
│   │   │   ├── library.py  # Subject content
│   │   │   ├── code.py     # Code execution
│   │   │   ├── resume.py   # Resume analysis
│   │   │   ├── interview.py # Interview coaching
│   │   │   ├── jobs.py     # Job matching
│   │   │   └── chat.py     # Chatbot
│   │   ├── models/         # SQLAlchemy ORM models
│   │   ├── schemas/        # Pydantic validation
│   │   ├── services/       # Business logic
│   │   ├── core/           # Config, security, DB
│   │   ├── seed/           # Seed data JSON files
│   │   └── main.py         # App entry point
│   └── requirements.txt     # Python dependencies
│
├── frontend/                # Next.js application
│   ├── app/
│   │   ├── page.tsx        # Pages (file-based routing)
│   │   ├── layout.tsx       # Root layout
│   │   └── globals.css      # Global styles
│   ├── components/          # Reusable React components
│   ├── package.json         # NPM dependencies
│   ├── tsconfig.json        # TypeScript config
│   └── tailwind.config.js   # Tailwind CSS config
│
├── ARCHITECTURE.md          # System design & API structure
├── API_REFERENCE.md         # Complete API documentation
├── QUICKSTART.md            # Quick setup guide
├── DEPLOYMENT.md            # Deployment instructions
├── README.md                # Main documentation
└── start.sh                 # One-command startup script
```

---

## Common Development Workflows

### Adding a New API Endpoint

#### Step 1: Define Pydantic Schema
```python
# backend/app/schemas/example.py
from pydantic import BaseModel

class ExampleRequest(BaseModel):
    name: str
    value: int

class ExampleResponse(BaseModel):
    id: int
    name: str
    created_at: datetime
```

#### Step 2: Define Database Model
```python
# backend/app/models/example.py
from sqlalchemy import Column, Integer, String, DateTime
from .base import Base
from datetime import datetime

class Example(Base):
    __tablename__ = "examples"
    
    id = Column(Integer, primary_key=True)
    name = Column(String(120), nullable=False)
    created_at = Column(DateTime, default=datetime.utcnow)
```

#### Step 3: Create API Route
```python
# backend/app/api/example.py
from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from ..schemas.example import ExampleRequest, ExampleResponse
from ..models.example import Example
from ..core.database import get_db

router = APIRouter(prefix="/example", tags=["example"])

@router.post("/", response_model=ExampleResponse)
def create_example(
    request: ExampleRequest,
    db: Session = Depends(get_db)
):
    """Create new example"""
    db_item = Example(name=request.name)
    db.add(db_item)
    db.commit()
    db.refresh(db_item)
    return db_item

@router.get("/{item_id}", response_model=ExampleResponse)
def get_example(item_id: int, db: Session = Depends(get_db)):
    """Get example by ID"""
    item = db.query(Example).filter(Example.id == item_id).first()
    if not item:
        raise HTTPException(status_code=404, detail="Not found")
    return item
```

#### Step 4: Register Router
```python
# backend/app/main.py
from app.api import example

app.include_router(example.router)
```

#### Step 5: Test with Swagger
Visit `http://localhost:8000/docs` and test the new endpoint.

---

### Adding a New Frontend Page

#### Step 1: Create Page File
```typescript
// frontend/app/example/page.tsx
'use client'

import { useState, useEffect } from 'react'
import SiteNav from '@/components/site-nav'

export default function ExamplePage() {
  const [data, setData] = useState(null)
  const [loading, setLoading] = useState(true)

  useEffect(() => {
    const fetchData = async () => {
      const res = await fetch(
        `${process.env.NEXT_PUBLIC_API_URL}/api/example`,
        {
          headers: {
            'Authorization': `Bearer ${localStorage.getItem('cc_token')}`
          }
        }
      )
      const result = await res.json()
      setData(result)
      setLoading(false)
    }

    fetchData()
  }, [])

  if (loading) return <div>Loading...</div>

  return (
    <main>
      <SiteNav />
      <section className="container mx-auto py-12">
        <h1 className="text-4xl font-bold mb-6">Example Page</h1>
        {/* Content here */}
      </section>
    </main>
  )
}
```

#### Step 2: Add Navigation Link
```typescript
// frontend/components/site-nav.tsx
// Add to navItems array:
{
  name: 'Example',
  href: '/example'
}
```

---

### Expanding Seed Data

#### Add DSA Questions
```bash
# Edit backend/app/seed/dsa_questions.json
# Add to the array:
{
  "id": 6,
  "slug": "merge-intervals",
  "title": "Merge Intervals",
  "topic": "Arrays",
  "difficulty": "Medium",
  "statement": "Given intervals, merge overlapping ones.",
  "examples": [
    {"input": "[[1,3],[2,6]]", "output": "[[1,6]]"}
  ],
  "constraints": "1 <= len(intervals) <= 10^4",
  "hints": ["Sort by start time", "Compare with previous interval"],
  "solution": "Sort and merge adjacent overlapping intervals",
  "sample_code": "def merge(intervals):\n    if not intervals: return []\n    intervals.sort()\n    merged = [intervals[0]]\n    for current in intervals[1:]:\n        if current[0] <= merged[-1][1]:\n            merged[-1][1] = max(merged[-1][1], current[1])\n        else:\n            merged.append(current)\n    return merged",
  "tags": ["Arrays", "Sorting", "Greedy"]
}
```

#### Add Subject Content
```bash
# Edit backend/app/seed/subject_library.json
# Add to the array:
{
  "subject": "DSA",
  "unit": "Sorting",
  "title": "Sorting Algorithms & Techniques",
  "overview": "Master sorting algorithms and their complexities.",
  "topics": ["Bubble Sort", "Quick Sort", "Merge Sort", "Heap Sort"],
  "definitions": [
    {
      "term": "Time Complexity",
      "definition": "QuickSort: O(n log n) avg, O(n²) worst"
    }
  ],
  "formulas": [],
  "interview_questions": [
    {
      "question": "Explain QuickSort and its worst case",
      "answer": "QuickSort uses pivot-based partitioning..."
    }
  ],
  "revision_notes": "Quick revision points...",
  "practice_prompts": ["Implement merge sort", "Find median of two sorted arrays"]
}
```

---

## Testing

### Backend Tests

#### Unit Test Example
```python
# backend/tests/test_auth.py
from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)

def test_register():
    response = client.post(
        "/api/auth/register",
        json={
            "name": "Test User",
            "email": "test@example.com",
            "password": "password123"
        }
    )
    assert response.status_code == 201
    assert "access_token" in response.json()

def test_login():
    response = client.post(
        "/api/auth/login",
        json={
            "email": "test@example.com",
            "password": "password123"
        }
    )
    assert response.status_code == 200
```

#### Run Tests
```bash
pip install pytest pytest-asyncio
pytest backend/tests/ -v
```

### Frontend Tests

```typescript
// frontend/__tests__/page.test.tsx
import { render, screen } from '@testing-library/react'
import HomePage from '@/app/page'

describe('HomePage', () => {
  it('renders heading', () => {
    render(<HomePage />)
    expect(screen.getByText(/Master placements/i)).toBeInTheDocument()
  })
})
```

#### Run Tests
```bash
cd frontend
npm run test
```

---

## Code Style & Conventions

### Python (Backend)
- **Formatter**: Black (auto-formats code)
  ```bash
  pip install black
  black backend/
  ```
- **Linter**: Pylint
  ```bash
  pip install pylint
  pylint backend/app/
  ```
- **Type Checking**: mypy
  ```bash
  pip install mypy
  mypy backend/app/
  ```

### TypeScript/JavaScript (Frontend)
- **Formatter**: Prettier
  ```bash
  cd frontend
  npx prettier --write .
  ```
- **Linter**: ESLint
  ```bash
  npm run lint
  ```

### Pre-commit Hooks (Optional)
```bash
pip install pre-commit

# Create .pre-commit-config.yaml
cat > .pre-commit-config.yaml << 'EOF'
repos:
  - repo: https://github.com/psf/black
    rev: 23.3.0
    hooks:
      - id: black
  - repo: https://github.com/PyCQA/pylint
    rev: v2.17.4
    hooks:
      - id: pylint
EOF

pre-commit install
```

---

## Debugging

### Backend Debugging

#### Print Debugging
```python
# In API route
print(f"DEBUG: user_id={user_id}, data={data}")
```

#### VS Code Debugger
Create `.vscode/launch.json`:
```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Python: FastAPI",
      "type": "python",
      "request": "launch",
      "module": "uvicorn",
      "args": ["app.main:app", "--reload"],
      "cwd": "${workspaceFolder}/backend",
      "jinja": true,
      "justMyCode": true
    }
  ]
}
```

Press F5 to start debugging with breakpoints.

### Frontend Debugging

#### Browser DevTools
- Open `http://localhost:3000`
- Press F12
- **Console**: See logs and errors
- **Network**: Monitor API calls
- **Application**: Check localStorage (JWT token)
- **Sources**: Set breakpoints in code

#### VS Code Debugger
Create `.vscode/launch.json`:
```json
{
  "version": "0.2.0",
  "configurations": [
    {
      "name": "Next.js",
      "type": "node",
      "request": "launch",
      "program": "${workspaceFolder}/frontend/node_modules/.bin/next",
      "args": ["dev"],
      "skipFiles": ["<node_internals>/**"]
    }
  ]
}
```

---

## Git Workflow

### Branch Naming
```
feature/add-video-explanations
bugfix/fix-resume-parsing
docs/update-deployment-guide
chore/update-dependencies
```

### Commit Messages
```
feat: Add video explanation feature for DSA
fix: Resolve resume parsing for docx files
docs: Update API reference
refactor: Extract code execution to service
test: Add test cases for auth
```

### Pull Request Process
1. Create feature branch: `git checkout -b feature/name`
2. Make changes with regular commits
3. Push to GitHub: `git push origin feature/name`
4. Open pull request with description
5. Wait for CI checks and review
6. Merge when approved

---

## Database Management

### View Database (SQLite)
```bash
# Install sqlite3 browser
brew install sqlitebrowser

# Open database
sqlitebrowser backend/careercraft.db
```

### View Database (PostgreSQL)
```bash
# Connect
psql postgresql://user:pass@localhost/careercraft

# Common queries
\dt                    # List tables
SELECT * FROM users;   # View users
```

### Reset Database
```bash
# SQLite
rm backend/careercraft.db
# Restart backend to recreate

# PostgreSQL
dropdb careercraft
createdb careercraft
```

---

## Performance Tips

### Backend
```python
# Use async for I/O operations
@app.get("/data")
async def get_data():
    async with aiohttp.ClientSession() as session:
        async with session.get(url) as resp:
            return await resp.json()

# Add caching
from functools import lru_cache
@lru_cache(maxsize=128)
def expensive_function(param):
    return result
```

### Frontend
```typescript
// Lazy load components
const HeavyComponent = dynamic(() => import('./HeavyComponent'))

// Memoize expensive computations
const memoizedValue = useMemo(() => computeExpensiveValue(a, b), [a, b])

// Use SWR for data fetching with caching
import useSWR from 'swr'
const { data, error } = useSWR('/api/data', fetcher)
```

---

## Documentation Standards

### Python Docstrings
```python
def get_user(user_id: int) -> User:
    """
    Retrieve user by ID.
    
    Args:
        user_id: Unique user identifier
        
    Returns:
        User object with full profile
        
    Raises:
        HTTPException: If user not found (404)
    """
    user = db.query(User).filter(User.id == user_id).first()
    if not user:
        raise HTTPException(status_code=404)
    return user
```

### TypeScript JSDoc
```typescript
/**
 * Fetch data from API with error handling
 * @param endpoint - API endpoint path
 * @param token - JWT authentication token
 * @returns Promise resolving to API response
 * @throws Error if request fails
 */
async function fetchAPI(endpoint: string, token: string): Promise<any> {
  // Implementation
}
```

---

## Common Issues & Solutions

| Issue | Solution |
|-------|----------|
| `ModuleNotFoundError: No module named 'fastapi'` | `pip install -r backend/requirements.txt` |
| `Cannot find module 'react'` | `npm install` in frontend/ |
| `CORS error in browser` | Check CORS config in `backend/app/main.py` |
| `Port 8000/3000 already in use` | `kill -9 $(lsof -t -i:8000)` |
| `JWT token expired` | Log out and log in again |
| `Database locked` | Delete `.db` file and restart |

---

## Resources

- **FastAPI Docs**: https://fastapi.tiangolo.com/
- **Next.js Docs**: https://nextjs.org/docs
- **SQLAlchemy Docs**: https://docs.sqlalchemy.org/
- **Tailwind CSS**: https://tailwindcss.com/docs
- **Pydantic**: https://docs.pydantic.dev/

---

## Contributing Guidelines

1. **Fork** the repository
2. **Create** a feature branch
3. **Make** your changes with clear commits
4. **Test** locally before pushing
5. **Submit** a pull request with description
6. **Respond** to feedback

---

**Welcome to CareerCraft development! 🚀**

Have questions? Check issues or create a discussion.
