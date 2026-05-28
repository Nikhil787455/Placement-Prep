from typing import Any, Dict, List
from uuid import uuid4
import hashlib
import re

ROLE_QUESTIONS = {
    'SDE': [
        'Can you explain the difference between a process and a thread, and how they share memory?',
        'How would you approach designing a scalable URL shortener like bit.ly?',
        'Explain the difference between a stack and a queue. In what scenarios would you use each?',
        'What are race conditions, and what mechanisms can be used to prevent them in concurrent programming?',
        'Describe how a hash table works under the hood, including how it handles collisions.'
    ],
    'Frontend Developer': [
        'What is the Virtual DOM in React, and how does it improve performance compared to direct DOM manipulation?',
        'Can you explain the difference between client-side rendering and server-side rendering?',
        'How do you manage state in a complex frontend application?',
        'Explain CSS specificity and the box model.',
        'What are Web Vitals, and how would you optimize a page for better Core Web Vitals?'
    ],
    'Backend Developer': [
        'How do you design a RESTful API? What are the key principles you follow?',
        'What is database normalization, and when might you choose to denormalize a database?',
        'Explain the differences between SQL and NoSQL databases. When would you choose one over the other?',
        'How do you handle authentication and authorization in a distributed architecture?',
        'Can you explain caching and strategies like write-through and cache-aside?'
    ],
    'Data Analyst': [
        'What steps do you take to clean and prepare a dataset with missing values and outliers?',
        'Explain the difference between supervised and unsupervised learning with examples.',
        'How would you write a SQL query to find the second highest salary in an employee table?',
        'What is the difference between correlation and causation? Give an example.',
        'Describe a time you used data visualization to influence a decision.'
    ],
    'ML Engineer': [
        'What is overfitting, and what techniques do you use to prevent it?',
        'Explain the bias-variance tradeoff.',
        'How do you approach hyperparameter tuning for a machine learning model?',
        'Describe the architecture of a CNN or Transformer.',
        'How would you deploy a machine learning model into production?'
    ],
    'Full Stack Developer': [
        'How do you decide which parts of an application should be rendered on the server versus the client?',
        'Explain middleware in web frameworks and give an example of its use.',
        'What steps do you take to secure a web application against XSS and CSRF?',
        'Describe how you would design the database schema for a social media feed.',
        'How do you handle asynchronous operations and promises in JavaScript?'
    ],
    'DevOps Engineer': [
        'What is CI/CD, and what are the key components of a robust CI/CD pipeline?',
        'Explain the difference between virtual machines and containers.',
        'How does Kubernetes handle container orchestration and service discovery?',
        'What is Infrastructure as Code, and what are the benefits of tools like Terraform?',
        'How do you implement monitoring and alerting for a distributed production system?'
    ]
}

SESSION_STORE: dict[str, dict[str, Any]] = {}
MAX_QUESTIONS = 7


def plan_interview(role: str, resume_data: dict[str, Any] | None = None) -> List[Dict[str, str]]:
    questions = build_personalized_questions(role, normalize_resume(resume_data))
    return [{'role': 'interviewer', 'text': question} for question in questions]


def start_interview_session(role: str, resume_data: dict[str, Any] | None = None) -> dict[str, Any]:
    resume = normalize_resume(resume_data)
    questions = build_personalized_questions(role, resume)
    session_id = f"session_{uuid4().hex[:12]}"
    first_question = questions[0]
    SESSION_STORE[session_id] = {
        'role': role,
        'resume': resume,
        'questions': questions,
        'index': 0,
        'transcript': [{'role': 'interviewer', 'text': first_question}],
        'answer_notes': []
    }
    return {
        'session_id': session_id,
        'role': role,
        'initial_question': first_question,
        'question_number': 1,
        'total_questions': len(questions),
        'focus_areas': build_focus_areas(role, resume),
        'resume_used': resume_has_signal(resume)
    }


def next_interview_turn(session_id: str, candidate_response: str) -> dict[str, Any]:
    session = SESSION_STORE.get(session_id)
    if not session:
        raise KeyError('Interview session not found')

    response = candidate_response.strip()
    if not response:
        return {
            'next_question': session['questions'][session['index']],
            'question_number': session['index'] + 1,
            'total_questions': len(session['questions']),
            'follow_up': 'Please answer the current question before moving ahead.',
            'done': False
        }

    session['transcript'].append({'role': 'candidate', 'text': response})
    note = answer_note(response, session['resume'])
    session['answer_notes'].append(note)

    if session['index'] + 1 >= len(session['questions']):
        feedback = feedback_from_transcript(session['transcript'], session['role'], session['resume'])
        return {
            'next_question': None,
            'question_number': len(session['questions']),
            'total_questions': len(session['questions']),
            'follow_up': note,
            'done': True,
            'score': score_transcript(session['transcript']),
            'feedback': feedback
        }

    session['index'] += 1
    next_question = session['questions'][session['index']]
    session['transcript'].append({'role': 'interviewer', 'text': next_question})
    return {
        'next_question': next_question,
        'question_number': session['index'] + 1,
        'total_questions': len(session['questions']),
        'follow_up': note,
        'done': False
    }


def get_interview_session(session_id: str) -> dict[str, Any] | None:
    return SESSION_STORE.get(session_id)


def normalize_resume(resume_data: dict[str, Any] | None) -> dict[str, Any]:
    if not resume_data:
        return {
            'skills': [],
            'projects': [],
            'experience': [],
            'education': [],
            'missing_skills': [],
            'matched_keywords': []
        }

    suggestions = resume_data.get('suggestions') or {}
    return {
        'skills': unique_strings((resume_data.get('skills') or []) + (suggestions.get('matched_keywords') or [])),
        'projects': unique_strings(resume_data.get('projects') or []),
        'experience': unique_strings(resume_data.get('experience') or []),
        'education': unique_strings(resume_data.get('education') or []),
        'missing_skills': unique_strings(suggestions.get('missing_skills') or []),
        'matched_keywords': unique_strings(suggestions.get('matched_keywords') or []),
        'score': resume_data.get('score')
    }


def build_personalized_questions(role: str, resume: dict[str, Any]) -> list[str]:
    skills = resume.get('skills', [])
    projects = resume.get('projects', [])
    experience = resume.get('experience', [])
    missing = resume.get('missing_skills', [])
    questions: list[str] = []

    if projects:
        questions.append(
            f"Your resume mentions this project: {resume_fragment(projects[0], 130)}. Walk me through the problem, your role, the tech stack, and one technical decision you made."
        )
    elif skills:
        questions.append(
            f"Your resume lists {join_natural(skills[:4])}. Pick one project where you used these skills and explain your contribution end to end."
        )
    else:
        questions.append('Tell me about a challenging technical project you worked on and the approach you took.')

    if len(projects) > 1:
        questions.append(
            f"For {resume_fragment(projects[1], 110)}, what was the hardest bug or design trade-off, and how did you solve it?"
        )

    if skills:
        questions.append(
            f"Let us go deeper into {skills[0]}. How does it work internally, and what mistakes should a developer avoid while using it?"
        )
    if len(skills) > 1:
        questions.append(
            f"Compare {skills[0]} and {skills[1]} in a real project. When would you choose one over the other?"
        )

    if experience:
        questions.append(
            f"Your resume includes this experience: {resume_fragment(experience[0], 120)}. What measurable impact did you create, and how did you validate it?"
        )

    if missing:
        questions.append(
            f"Your resume has limited evidence of {missing[0]}. If this role required it, how would you approach learning and applying it in a project?"
        )

    questions.extend(rotated_role_questions(role, resume))
    questions.extend([
        'Explain the time and space complexity of one solution or feature from your resume.',
        'Describe a time you received feedback on your work. What changed in your approach after that?'
    ])

    return dedupe_questions(questions)[:MAX_QUESTIONS]


def rotated_role_questions(role: str, resume: dict[str, Any]) -> list[str]:
    questions = ROLE_QUESTIONS.get(role, ROLE_QUESTIONS['SDE'])
    signature = '|'.join(resume.get('skills', []) + resume.get('projects', []) + [role])
    if not signature.strip('|'):
        return questions
    offset = int(hashlib.sha256(signature.encode('utf-8')).hexdigest(), 16) % len(questions)
    return questions[offset:] + questions[:offset]


def build_focus_areas(role: str, resume: dict[str, Any]) -> list[str]:
    focus = []
    if resume.get('projects'):
        focus.append('resume projects')
    if resume.get('skills'):
        focus.append(f"skills: {join_natural(resume['skills'][:3])}")
    if resume.get('missing_skills'):
        focus.append(f"gap practice: {join_natural(resume['missing_skills'][:2])}")
    focus.append(f"{role} fundamentals")
    return focus


def answer_note(response: str, resume: dict[str, Any]) -> str:
    words = response.split()
    lowered = response.lower()
    if len(words) < 20:
        return 'Add more detail: describe the context, your exact action, the trade-off, and the result.'
    if not any(marker in lowered for marker in ['because', 'example', 'project', 'used', 'built', 'designed', 'implemented']):
        return 'Good start. Make the answer stronger by connecting it to a concrete project or implementation choice.'
    if not re.search(r'\d|%|users|latency|time|space|complexity|performance', lowered):
        return 'Clear answer. Add one metric, complexity, or measurable result to make it interview-ready.'

    resume_skills = [skill.lower() for skill in resume.get('skills', [])]
    if resume_skills and not any(skill in lowered for skill in resume_skills[:5]):
        return 'Strong structure. Try naming the resume skill or tool you used so the interviewer can connect it to your profile.'
    return 'Good answer. Keep that structure: context, decision, trade-off, and measurable result.'


def score_transcript(transcript: List[Dict[str, str]]) -> int:
    positive_signals = 0
    total_words = 0
    for entry in transcript:
        if entry['role'] != 'candidate':
            continue
        text = entry['text'].lower()
        words = text.split()
        total_words += len(words)
        if len(words) > 20:
            positive_signals += 1
        if any(keyword in text for keyword in ['because', 'example', 'project', 'design', 'time', 'space', 'data', 'trade-off']):
            positive_signals += 1
        if re.search(r'\d|%|users|latency|complexity|performance', text):
            positive_signals += 1

    base_score = 40
    word_bonus = min(30, total_words // 15)
    signal_bonus = positive_signals * 4
    return min(100, base_score + word_bonus + signal_bonus)


def feedback_from_transcript(
    transcript: List[Dict[str, str]],
    role: str,
    resume: dict[str, Any] | None = None
) -> Dict[str, Any]:
    score = score_transcript(transcript)
    resume = resume or {}
    skills = resume.get('skills', [])
    missing = resume.get('missing_skills', [])

    if score >= 80:
        feedback = f'Excellent performance for the {role} role. Your answers had depth, examples, and clear reasoning.'
        depth = 'Keep sharpening edge cases, trade-offs, and performance bottlenecks.'
    elif score >= 60:
        feedback = f'Good effort for the {role} role. Your answers are understandable, but a few need more concrete project detail.'
        depth = 'Use the STAR format and include implementation decisions, alternatives, and outcomes.'
    else:
        feedback = f'You need more preparation for the {role} role. Several answers were too brief or too generic.'
        depth = 'Practice explaining one resume project end to end with problem, stack, approach, result, and complexity.'

    strengths = {
        'communication': 'Answers were easy to follow when you gave context before the solution.',
        'technical': f"Best resume-aligned areas to emphasize: {join_natural(skills[:4]) if skills else 'projects, fundamentals, and problem solving'}."
    }
    weaknesses = {
        'depth': depth,
        'examples': 'Use more specific project examples and measurable impact.'
    }
    improvement = {
        'next_steps': build_next_steps(role, missing)
    }

    return {
        'feedback': feedback,
        'strengths': strengths,
        'weaknesses': weaknesses,
        'improvement': improvement
    }


def build_next_steps(role: str, missing: list[str]) -> str:
    if missing:
        return (
            f'For {role}, revise your resume projects and practice questions around '
            f"{join_natural(missing[:3])}. Prepare one short example for each gap."
        )
    return f'For {role}, prepare deeper follow-ups on your strongest project, complexity analysis, and trade-offs.'


def unique_strings(values: list[Any]) -> list[str]:
    result = []
    seen = set()
    for value in values:
        text = str(value).strip()
        key = text.lower()
        if text and key not in seen:
            seen.add(key)
            result.append(text)
    return result


def dedupe_questions(questions: list[str]) -> list[str]:
    result = []
    seen = set()
    for question in questions:
        key = re.sub(r'[^a-z0-9]+', ' ', question.lower()).strip()
        if key and key not in seen:
            seen.add(key)
            result.append(question)
    return result


def resume_has_signal(resume: dict[str, Any]) -> bool:
    return bool(resume.get('skills') or resume.get('projects') or resume.get('experience'))


def shorten(text: str, limit: int) -> str:
    clean = re.sub(r'\s+', ' ', text).strip()
    if len(clean) <= limit:
        return clean
    return clean[: limit - 3].rstrip() + '...'


def resume_fragment(text: str, limit: int) -> str:
    return shorten(text, limit).rstrip(' .;:')


def join_natural(items: list[str]) -> str:
    if not items:
        return ''
    if len(items) == 1:
        return items[0]
    if len(items) == 2:
        return f"{items[0]} and {items[1]}"
    return f"{', '.join(items[:-1])}, and {items[-1]}"
