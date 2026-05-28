# CareerCraft - Quick Start Guide

## ⚡ 5-Minute Setup

### Prerequisites
- **macOS 10.15+** or Linux/Windows with WSL2
- **Python 3.10+** installed
- **Node.js 18+** and npm installed
- **PostgreSQL 13+** (or use SQLite for development)

### Step 1: Clone & Navigate
```bash
cd /Users/shivuku/Inter_Project
```

### Step 2: Backend Setup
```bash
# Create Python virtual environment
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
SECRET_KEY=your-super-secret-key-change-this
ACCESS_TOKEN_EXPIRE_MINUTES=480
FRONTEND_URL=http://localhost:3000
```

### Step 3: Frontend Setup
```bash
# Install dependencies
cd frontend
npm install

# Create environment file
echo "NEXT_PUBLIC_API_URL=http://localhost:8000" > .env.local

cd ..
```

### Step 4: Start Application
```bash
# Make startup script executable
chmod +x start.sh

# Start both backend and frontend
./start.sh
```

**What happens**:
- Backend starts on `http://localhost:8000`
- Frontend starts on `http://localhost:3000`
- API docs available at `http://localhost:8000/docs`

## 🧪 Testing the Application

### Test 1: User Registration
1. Open `http://localhost:3000` in browser
2. Click **Sign Up**
3. Enter name, email, password
4. Click **Create Account**
5. ✅ Redirected to dashboard

### Test 2: DSA Practice
1. Click **Practice** → **DSA Problems**
2. See 5 sample questions
3. Click on "Two Sum"
4. Write Python solution:
```python
def twoSum(arr):
    seen = set()
    for num in arr:
        if target - num in seen:
            return [num, target - num]
        seen.add(num)
    return []
```
5. Click **Run Code**
6. ✅ See output in console

### Test 3: Resume Analysis
1. Click **Practice** → **Resume Analyzer**
2. Upload a resume (PDF or DOCX)
3. Select role: "Software Engineer"
4. Click **Analyze Resume**
5. ✅ See ATS score (0-100), extracted skills, suggestions

### Test 4: Interview Coaching
1. Click **Practice** → **AI Interview**
2. Select role: "Backend Engineer"
3. Click **Start Interview**
4. Read question, type your answer
5. Click **Next**
6. After 5 questions, click **Finish**
7. ✅ See score, feedback, strengths/weaknesses

### Test 5: Subject Library
1. Click **Study** → **Subject Library**
2. Pick subject (e.g., "DBMS")
3. Click unit (e.g., "Normalization")
4. ✅ See complete notes, formulas, Q&A, revision notes

### Test 6: Chatbot
1. Click **Practice** → **Ask ChatBot**
2. Type question: "What is a binary search tree?"
3. Click **Send**
4. ✅ Get answer with sources

### Test 7: Job Recommendations
1. Click **Explore** → **Job Recommendations**
2. ✅ See 3 sample jobs with match scores (85%, 72%, 60%)
3. Click job card for details

## 🔌 API Testing with cURL

### Register User
```bash
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "name": "John Doe",
    "email": "john@example.com",
    "password": "password123"
  }'
```

Response:
```json
{
  "user_id": 1,
  "access_token": "eyJhbGc...",
  "token_type": "bearer"
}
```

### Login
```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "john@example.com",
    "password": "password123"
  }'
```

### Get DSA Questions
```bash
curl http://localhost:8000/api/dsa
```

### Get Specific Question
```bash
curl http://localhost:8000/api/dsa/two-sum
```

### Run Code
```bash
curl -X POST http://localhost:8000/api/code/run \
  -H "Content-Type: application/json" \
  -d '{
    "language": "python",
    "code": "print(2 + 2)",
    "stdin": ""
  }'
```

Response:
```json
{
  "stdout": "4\n",
  "stderr": "",
  "exit_code": 0
}
```

### Upload Resume
```bash
curl -X POST http://localhost:8000/api/resume/upload \
  -H "Authorization: Bearer YOUR_TOKEN" \
  -F "file=@resume.pdf" \
  -F "role=SDE"
```

### Get Chat Response
```bash
curl -X POST http://localhost:8000/api/chat/ask \
  -H "Content-Type: application/json" \
  -d '{
    "query": "What is dynamic programming?"
  }'
```

### Get Job Recommendations
```bash
curl -X POST http://localhost:8000/api/jobs \
  -H "Content-Type: application/json" \
  -d '{
    "role": "Backend Engineer",
    "resume_skills": ["Python", "Django", "PostgreSQL", "Docker"]
  }'
```

## 📊 Access API Documentation

Once running, visit:
```
http://localhost:8000/docs
```

This opens **Swagger UI** with:
- All endpoints listed
- Request/response schemas
- "Try it out" buttons for testing
- Real-time validation

## 🗄️ Database Initialization

### Using SQLite (default):
No setup needed! Database creates automatically on first run.

### Using PostgreSQL:
```bash
# Install PostgreSQL
brew install postgresql@15  # macOS

# Create database
createdb careercraft

# Update backend/.env
DATABASE_URL=postgresql://user:password@localhost/careercraft

# Run migrations (future)
# alembic upgrade head
```

## 📁 Project Structure Reference

```
/Users/shivuku/Inter_Project/
├── backend/                    # FastAPI application
│   ├── app/
│   │   ├── api/               # Route handlers (9 modules)
│   │   ├── models/            # SQLAlchemy ORM (9 tables)
│   │   ├── schemas/           # Pydantic validation (8 schemas)
│   │   ├── services/          # Business logic (4 services)
│   │   ├── core/              # Config, security, DB setup
│   │   ├── seed/              # JSON seed data
│   │   └── main.py            # App initialization
│   ├── requirements.txt        # Python dependencies
│   └── .env.example            # Environment template
│
├── frontend/                   # Next.js application
│   ├── app/
│   │   ├── page.tsx            # Landing page
│   │   ├── login/page.tsx       # Login page
│   │   ├── register/page.tsx    # Register page
│   │   ├── dashboard/page.tsx   # User dashboard
│   │   ├── dsa/                 # DSA module pages
│   │   ├── library/             # Content library pages
│   │   ├── interview/page.tsx    # Interview coach page
│   │   ├── resume/page.tsx       # Resume analyzer
│   │   ├── chat/page.tsx         # Chatbot page
│   │   ├── jobs/page.tsx         # Job recommendations
│   │   ├── layout.tsx            # Root layout
│   │   └── globals.css           # Global styles
│   ├── components/             # Reusable components
│   ├── package.json            # Dependencies
│   ├── tailwind.config.js       # Tailwind configuration
│   └── tsconfig.json            # TypeScript configuration
│
├── start.sh                     # Startup script
├── .gitignore                   # Git ignore rules
├── README.md                    # Main documentation
└── ARCHITECTURE.md              # Architecture details
```

## 🛠️ Common Commands

```bash
# Start only backend
source backend_venv/bin/activate
cd backend
uvicorn app.main:app --reload --host 0.0.0.0 --port 8000

# Start only frontend
cd frontend
npm run dev

# Stop all processes
# Press Ctrl+C in each terminal

# View backend logs
# Check terminal running uvicorn

# View frontend logs
# Check terminal running next dev

# Reset database (SQLite)
rm backend/careercraft.db
# Restart backend to recreate

# Install new backend package
source backend_venv/bin/activate
pip install package_name
pip freeze > backend/requirements.txt

# Install new frontend package
cd frontend
npm install package_name
```

## 🐛 Troubleshooting

### Backend won't start
```
Error: Module not found
→ Solution: pip install -r backend/requirements.txt

Error: Database locked
→ Solution: rm backend/careercraft.db && restart
```

### Frontend shows "Cannot find module"
```
Error: Module '@/components/...' not found
→ Solution: npm install in frontend/

Error: Port 3000 already in use
→ Solution: kill -9 $(lsof -t -i:3000) or use PORT=3001 npm run dev
```

### API returns 401 Unauthorized
```
→ Solution: Token expired, log in again
→ Check localStorage: DevTools → Application → Local Storage
```

### Code execution times out
```
→ Solution: Infinite loop detected or too slow code
→ Maximum execution: 8 seconds
```

## 📚 Next Steps

1. **Expand Seed Data**: Add 150+ DSA questions to `backend/app/seed/dsa_questions.json`
2. **Database Migration**: Move from SQLite to PostgreSQL for production
3. **Deploy**: Use Railway.app, Vercel, or AWS (see README.md)
4. **Admin Panel**: Create CMS for managing questions and content
5. **Advanced Features**: Video explanations, mock tests, leaderboards

## 💡 Pro Tips

- Use DevTools (F12) to inspect network requests
- Check browser console for frontend errors
- Check backend terminal for API errors
- Use Swagger UI (/docs) to test endpoints safely
- JWT token stored in localStorage: `cc_token`

## 🆘 Need Help?

- **Swagger API Docs**: http://localhost:8000/docs
- **Architecture Guide**: See ARCHITECTURE.md
- **Database Schema**: See README.md → Database Schema
- **Code Comments**: Each file has inline documentation

---

**Happy Learning! 🚀**

Built with ❤️ for placement preparation success.
