# CareerCraft – AI-Powered Placement Preparation Platform

CareerCraft is an intelligent placement preparation platform designed to help students and job seekers prepare for coding interviews, technical subjects, resume building, and career opportunities through an interactive and AI-driven experience.

The platform combines coding practice, interview preparation, resume analysis, and smart job recommendations into one unified ecosystem.

---

# 🚀 Key Features

## 🔐 Authentication System
- Secure user registration and login
- JWT-based authentication
- Password recovery and session management
- Protected dashboard access

## 💻 Coding Practice Studio
- Online code editor with execution support
- Supports Python, Java, and C programming languages
- Compile, run, and test code instantly
- Real-time execution output and error handling

## 📘 DSA Preparation Hub
- Structured Data Structures & Algorithms practice
- Questions categorized by topic and difficulty
- Hints, explanations, and optimized solutions
- Expandable question repository

## 📚 Subject Learning Library

Comprehensive placement preparation materials for:
- DBMS
- Operating Systems
- Computer Networks
- Data Structures

Includes:
- Unit-wise notes
- Important definitions
- Formulas and concepts
- Interview preparation questions
- Revision materials

## 🎤 AI Mock Interview System
- Role-based interview simulations
- Interactive interview sessions
- AI-generated feedback and scoring
- Performance analysis with improvement suggestions

## 📄 Resume Analyzer
- Resume upload and parsing
- ATS score generation
- Skill extraction and analysis
- Personalized career roadmap suggestions
- Resume improvement recommendations

## 🎯 Smart Job Recommendation Engine
- Personalized job matching
- Skill-based recommendations
- Role-specific opportunities
- Matching score and explanation system

## 🤖 Technical Doubt Solver
- AI-powered chatbot support
- Technical question answering
- Subject and coding assistance
- Knowledge-base-driven responses

---

# 🛠️ Technology Stack

## Frontend
- Next.js 14
- React 18
- Tailwind CSS
- Framer Motion

## Backend
- FastAPI
- SQLAlchemy ORM
- PostgreSQL

## Additional Technologies
- JWT Authentication
- Docker-based code execution
- REST APIs
- Pydantic validation

---

# 📂 Project Structure

```bash
CareerCraft/
│
├── frontend/
│   ├── app/
│   ├── components/
│   ├── styles/
│   ├── package.json
│   └── tailwind.config.js
│
├── backend/
│   ├── app/
│   │   ├── api/
│   │   ├── core/
│   │   ├── models/
│   │   ├── schemas/
│   │   ├── services/
│   │   ├── seed/
│   │   └── main.py
│   │
│   ├── requirements.txt
│   └── .env
│
├── .gitignore
└── README.md
```

---

#  Getting Started

## Prerequisites
Ensure the following tools are installed:
- Python 3.9+
- Node.js 16+
- PostgreSQL

---

# Backend Setup

```bash
cd backend

python -m venv venv

# Activate virtual environment

# Windows
venv\Scripts\activate

# Linux/Mac
source venv/bin/activate

pip install -r requirements.txt

uvicorn app.main:app --reload
```

Backend Server:
```bash
http://localhost:8000
```

---

#  Frontend Setup

```bash
cd frontend

npm install

npm run dev
```

Frontend Server:
```bash
http://localhost:3000
```

---

# 📑 API Documentation

FastAPI automatically generates API documentation.

Swagger UI:
```bash
http://localhost:8000/docs
```

---

# Main API Endpoints

## Authentication
- `POST /auth/register`
- `POST /auth/login`
- `POST /auth/forgot-password`

## DSA Module
- `GET /dsa`
- `GET /dsa/{slug}`
- `POST /code/run`

## Resume Module
- `POST /resume/upload`
- `GET /resume/history`

## Interview Module
- `POST /interview/start`
- `POST /interview/turn`
- `POST /interview/submit`

## Chatbot Module
- `POST /chat/ask`

---

# 🗄️ Database Design

## Users Table
Stores:
- User information
- Login credentials
- Roles and profile data

## DSA Questions Table
Contains:
- Problem statements
- Constraints
- Hints
- Solutions
- Tags and difficulty levels

## Resume Uploads Table
Stores:
- Uploaded resume data
- Extracted skills
- ATS score
- Suggestions

## Interview Sessions Table
Contains:
- Interview transcripts
- Scores
- Feedback reports
- Improvement areas

## Job Listings Table
Stores:
- Job opportunities
- Required skills
- Experience level
- Company details

---

# Security Features

- JWT token authentication
- Password hashing using bcrypt
- ORM-based SQL injection prevention
- Input validation with Pydantic
- Secure resume uploads
- CORS protection configuration

---

# UI/UX Features

- Modern light-themed interface
- Responsive design for all devices
- Interactive animations using Framer Motion
- Smooth transitions and hover effects
- Accessible and user-friendly components
- Clean typography and dashboard layout

---

# Deployment

## Docker Deployment

```bash
docker build -t careercraft .

docker run -p 8000:8000 careercraft
```

---

# Cloud Deployment Options

## Frontend Hosting
- Vercel
- Netlify
- AWS Amplify

## Backend Hosting
- Render
- Railway
- Heroku
- DigitalOcean

## Database Hosting
- Supabase
- AWS RDS
- Google Cloud SQL

---

# Environment Variables

## Backend `.env`

```env
DATABASE_URL=postgresql://user:password@localhost:5432/careercraft
SECRET_KEY=your_secret_key
ACCESS_TOKEN_EXPIRE_MINUTES=180
FRONTEND_URL=http://localhost:3000
```

## Frontend `.env.local`

```env
NEXT_PUBLIC_API_URL=http://localhost:8000
```

---

# Future Enhancements

- GPT-powered interview evaluation
- AI-generated coding hints
- Vector-search-based chatbot
- Personalized learning roadmap
- Real-time collaborative coding rooms
- Company-specific preparation tracks

---

# Vision

CareerCraft aims to simplify placement preparation by integrating coding practice, interview preparation, technical learning, resume analysis, and AI assistance into a single intelligent platform.

The goal is to provide students with a smarter and more personalized path toward career success.




