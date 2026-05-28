'use client';
import { useEffect, useState } from 'react';
import Link from 'next/link';
import { SiteNav } from '@/components/site-nav';

const roles = ['SDE', 'Frontend Developer', 'Backend Developer', 'Data Analyst', 'ML Engineer', 'Full Stack Developer', 'DevOps Engineer'];

interface ResumeAnalysis {
  score?: number;
  skills?: string[];
  projects?: string[];
  experience?: string[];
  suggestions?: {
    missing_skills?: string[];
    matched_keywords?: string[];
  };
}

interface InterviewMessage {
  role: 'interviewer' | 'candidate' | 'coach';
  text: string;
}

interface InterviewFeedback {
  feedback?: string;
  strengths?: Record<string, string>;
  weaknesses?: Record<string, string>;
  improvement?: Record<string, string>;
}

interface StartResponse {
  session_id: string;
  initial_question: string;
  question_number: number;
  total_questions: number;
  focus_areas: string[];
  resume_used: boolean;
}

interface TurnResponse {
  next_question?: string | null;
  question_number: number;
  total_questions: number;
  follow_up?: string;
  done: boolean;
  score?: number;
  feedback?: InterviewFeedback;
}

export default function InterviewPage() {
  const [selectedRole, setSelectedRole] = useState('SDE');
  const [started, setStarted] = useState(false);
  const [starting, setStarting] = useState(false);
  const [submitting, setSubmitting] = useState(false);
  const [sessionId, setSessionId] = useState('');
  const [messages, setMessages] = useState<InterviewMessage[]>([]);
  const [answer, setAnswer] = useState('');
  const [questionNumber, setQuestionNumber] = useState(1);
  const [totalQuestions, setTotalQuestions] = useState(0);
  const [focusAreas, setFocusAreas] = useState<string[]>([]);
  const [resumeUsed, setResumeUsed] = useState(false);
  const [hasResume, setHasResume] = useState(false);
  const [error, setError] = useState('');
  const [finalScore, setFinalScore] = useState<number | null>(null);
  const [finalFeedback, setFinalFeedback] = useState<InterviewFeedback | null>(null);

  useEffect(() => {
    setHasResume(Boolean(readLatestResume()));
  }, []);

  const startInterview = async () => {
    setStarting(true);
    setError('');
    setFinalScore(null);
    setFinalFeedback(null);
    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
      const token = localStorage.getItem('cc_token');
      if (!token) {
        throw new Error('Log in first so your mock interview can be saved to database history.');
      }
      const resume = readLatestResume();
      const response = await fetch(`${apiUrl}/api/interview/start`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${token}` },
        body: JSON.stringify({ role: selectedRole, resume })
      });
      const data = (await response.json()) as StartResponse & { detail?: string };
      if (!response.ok) throw new Error(data.detail || 'Could not start interview');

      setSessionId(data.session_id);
      setMessages([{ role: 'interviewer', text: data.initial_question }]);
      setQuestionNumber(data.question_number);
      setTotalQuestions(data.total_questions);
      setFocusAreas(data.focus_areas || []);
      setResumeUsed(data.resume_used);
      setStarted(true);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not start interview. Make sure the backend is running.');
    } finally {
      setStarting(false);
    }
  };

  const sendAnswer = async () => {
    const cleanAnswer = answer.trim();
    if (!cleanAnswer || !sessionId || submitting || finalFeedback) return;

    setMessages((prev) => [...prev, { role: 'candidate', text: cleanAnswer }]);
    setAnswer('');
    setSubmitting(true);
    setError('');
    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
      const token = localStorage.getItem('cc_token');
      if (!token) {
        throw new Error('Log in first so your mock interview can be saved to database history.');
      }
      const response = await fetch(`${apiUrl}/api/interview/turn?session_id=${encodeURIComponent(sessionId)}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json', Authorization: `Bearer ${token}` },
        body: JSON.stringify({ candidate_response: cleanAnswer })
      });
      const data = (await response.json()) as TurnResponse & { detail?: string };
      if (!response.ok) throw new Error(data.detail || 'Could not send response');

      setQuestionNumber(data.question_number);
      setTotalQuestions(data.total_questions);
      const nextMessages: InterviewMessage[] = [];
      if (data.follow_up) nextMessages.push({ role: 'coach', text: data.follow_up });
      if (data.done) {
        setFinalScore(typeof data.score === 'number' ? data.score : null);
        setFinalFeedback(data.feedback || null);
      } else if (data.next_question) {
        nextMessages.push({ role: 'interviewer', text: data.next_question });
      }
      if (nextMessages.length) {
        setMessages((prev) => [...prev, ...nextMessages]);
      }
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Could not send response. Make sure the backend is running.');
    } finally {
      setSubmitting(false);
    }
  };

  const resetInterview = () => {
    setStarted(false);
    setSessionId('');
    setMessages([]);
    setAnswer('');
    setQuestionNumber(1);
    setTotalQuestions(0);
    setFocusAreas([]);
    setResumeUsed(false);
    setFinalScore(null);
    setFinalFeedback(null);
    setError('');
    setHasResume(Boolean(readLatestResume()));
  };

  return (
    <main>
      <SiteNav />
      <section className="mx-auto max-w-7xl px-5 py-20">
        {!started ? (
          <>
            <div className="mb-12 space-y-3">
              <p className="text-sm uppercase tracking-[0.3em] text-sky-600">AI-powered coaching</p>
              <h1 className="text-4xl font-semibold text-slate-950">Mock Interview</h1>
              <p className="max-w-2xl text-sm leading-7 text-slate-600">Practice role-based interviews with questions adapted to your latest resume analysis.</p>
            </div>
            <div className="grid gap-8 lg:grid-cols-2">
              <div className="rounded-3xl border border-slate-200 bg-white p-8 shadow-soft space-y-6">
                <div>
                  <p className="mb-4 font-semibold text-slate-900">Select your role</p>
                  <div className="grid gap-3 grid-cols-2">
                    {roles.map((role) => (
                      <button key={role} onClick={() => setSelectedRole(role)} className={`rounded-2xl px-4 py-3 text-sm font-semibold transition ${selectedRole === role ? 'bg-sky-600 text-white' : 'bg-slate-100 text-slate-900 hover:bg-slate-200'}`}>
                        {role}
                      </button>
                    ))}
                  </div>
                </div>
                <div className={`rounded-2xl p-4 text-sm ${hasResume ? 'bg-green-50 text-green-800' : 'bg-yellow-50 text-yellow-800'}`}>
                  {hasResume ? (
                    <p>Your latest resume analysis will be used for personalized project and skill questions.</p>
                  ) : (
                    <p>
                      No resume analysis found yet. You can still practice role questions, or{' '}
                      <Link href="/resume" className="font-semibold underline">
                        upload a resume
                      </Link>{' '}
                      first for a more personalized session.
                    </p>
                  )}
                </div>
                {error && <p className="rounded-2xl bg-red-50 p-4 text-sm text-red-700">{error}</p>}
                <button onClick={startInterview} disabled={starting} className="w-full rounded-full bg-sky-600 px-6 py-3 text-sm font-semibold text-white shadow-lg transition hover:bg-sky-700 disabled:opacity-60">
                  {starting ? 'Starting...' : `Start ${selectedRole} interview`}
                </button>
              </div>
              <div className="rounded-3xl border border-slate-200 bg-gradient-to-br from-sky-50 to-indigo-50 p-8 shadow-soft">
                <p className="mb-4 font-semibold text-slate-900">Interview preparation tips</p>
                <div className="aspect-video rounded-2xl overflow-hidden bg-slate-200">
                  <iframe
                    src="https://www.youtube.com/embed/8hly31xKli0"
                    title="Algorithms and Data Structures Tutorial - freeCodeCamp"
                    className="w-full h-full"
                    allow="accelerometer; autoplay; clipboard-write; encrypted-media; gyroscope; picture-in-picture; web-share"
                    allowFullScreen
                  />
                </div>
                <div className="mt-4 space-y-4 text-sm text-slate-700">
                  <div>
                    <p className="font-semibold">Questions</p>
                    <p className="mt-1 text-slate-600">Role fundamentals, resume projects, skills, and gaps.</p>
                  </div>
                  <div>
                    <p className="font-semibold">Flow</p>
                    <p className="mt-1 text-slate-600">Answer each question, get a short coaching note, then move to the next question.</p>
                  </div>
                  <div>
                    <p className="font-semibold">Feedback</p>
                    <p className="mt-1 text-slate-600">Final score, strengths, weaknesses, and next steps.</p>
                  </div>
                </div>
              </div>
            </div>
          </>
        ) : (
          <div className="mx-auto max-w-4xl space-y-6">
            <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
              <div className="flex flex-wrap items-center justify-between gap-4">
                <div>
                  <p className="text-sm uppercase tracking-[0.3em] text-sky-600">{selectedRole}</p>
                  <h1 className="mt-2 text-3xl font-semibold text-slate-950">Interview in progress</h1>
                  <p className="mt-2 text-sm text-slate-500">
                    Question {questionNumber} of {totalQuestions} {resumeUsed ? 'with resume personalization' : 'with role-based questions'}
                  </p>
                </div>
                <button onClick={resetInterview} className="rounded-full border border-slate-200 bg-white px-5 py-2 text-sm font-semibold text-slate-900 transition hover:bg-slate-50">
                  End
                </button>
              </div>
              {focusAreas.length > 0 && (
                <div className="mt-5 flex flex-wrap gap-2">
                  {focusAreas.map((area) => (
                    <span key={area} className="rounded-full bg-slate-100 px-3 py-1 text-xs font-semibold text-slate-700">
                      {area}
                    </span>
                  ))}
                </div>
              )}
            </div>

            <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
              <div className="max-h-[28rem] space-y-4 overflow-auto pr-2">
                {messages.map((message, index) => (
                  <div key={`${message.role}-${index}`} className={`flex ${message.role === 'candidate' ? 'justify-end' : 'justify-start'}`}>
                    <div className={`max-w-[86%] rounded-2xl px-4 py-3 text-sm leading-6 ${bubbleClass(message.role)}`}>
                      <p className="mb-1 text-xs font-semibold uppercase tracking-[0.18em] opacity-70">{message.role === 'candidate' ? 'You' : message.role === 'coach' ? 'Coach' : 'Interviewer'}</p>
                      <p className="whitespace-pre-wrap">{message.text}</p>
                    </div>
                  </div>
                ))}
                {submitting && <p className="text-sm text-slate-500">Preparing next question...</p>}
              </div>

              {!finalFeedback ? (
                <div className="mt-6 space-y-3">
                  <textarea
                    value={answer}
                    onChange={(event) => setAnswer(event.target.value)}
                    className="w-full rounded-2xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-900 outline-none focus:ring-2 focus:ring-sky-500"
                    rows={5}
                    placeholder="Your response..."
                  />
                  {error && <p className="rounded-2xl bg-red-50 p-4 text-sm text-red-700">{error}</p>}
                  <button onClick={sendAnswer} disabled={!answer.trim() || submitting} className="rounded-full bg-sky-600 px-6 py-3 text-sm font-semibold text-white transition hover:bg-sky-700 disabled:opacity-60">
                    {submitting ? 'Sending...' : 'Send answer'}
                  </button>
                </div>
              ) : (
                <FinalFeedback score={finalScore} feedback={finalFeedback} onRestart={resetInterview} />
              )}
            </div>
          </div>
        )}
      </section>
    </main>
  );
}

function readLatestResume(): ResumeAnalysis | null {
  try {
    const raw = localStorage.getItem('cc_latest_resume');
    return raw ? (JSON.parse(raw) as ResumeAnalysis) : null;
  } catch {
    return null;
  }
}

function bubbleClass(role: InterviewMessage['role']) {
  if (role === 'candidate') return 'bg-sky-600 text-white';
  if (role === 'coach') return 'bg-green-50 text-green-900';
  return 'bg-slate-100 text-slate-900';
}

function FinalFeedback({ score, feedback, onRestart }: { score: number | null; feedback: InterviewFeedback; onRestart: () => void }) {
  const strengths = Object.values(feedback.strengths || {});
  const weaknesses = Object.values(feedback.weaknesses || {});
  const improvements = Object.values(feedback.improvement || {});

  return (
    <div className="mt-6 rounded-3xl bg-slate-50 p-6">
      <p className="text-sm uppercase tracking-[0.3em] text-sky-600">Final feedback</p>
      <div className="mt-3 flex flex-wrap items-end gap-4">
        {score !== null && (
          <div>
            <p className="text-5xl font-semibold text-slate-950">{score}</p>
            <p className="text-sm text-slate-500">out of 100</p>
          </div>
        )}
        <p className="max-w-2xl text-sm leading-7 text-slate-700">{feedback.feedback}</p>
      </div>
      <FeedbackList title="Strengths" items={strengths} />
      <FeedbackList title="Areas to improve" items={weaknesses} />
      <FeedbackList title="Next steps" items={improvements} />
      <button onClick={onRestart} className="mt-6 rounded-full bg-slate-900 px-6 py-3 text-sm font-semibold text-white transition hover:bg-slate-800">
        Start another interview
      </button>
    </div>
  );
}

function FeedbackList({ title, items }: { title: string; items: string[] }) {
  if (!items.length) return null;
  return (
    <div className="mt-5">
      <p className="font-semibold text-slate-900">{title}</p>
      <ul className="mt-2 space-y-2">
        {items.map((item) => (
          <li key={item} className="text-sm leading-6 text-slate-600">
            {item}
          </li>
        ))}
      </ul>
    </div>
  );
}
