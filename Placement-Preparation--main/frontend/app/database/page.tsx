'use client';

import Link from 'next/link';
import { useEffect, useState } from 'react';
import { SiteNav } from '@/components/site-nav';

interface HistoryUser {
  id: number;
  name: string;
  email: string;
  role?: string;
  created_at?: string;
}

interface ResumeHistoryItem {
  id: number;
  file_name: string;
  file_type: string;
  role_selected?: string;
  score: number;
  skills: string[];
  keywords: string[];
  uploaded_at?: string;
}

interface InterviewHistoryItem {
  id: number;
  role: string;
  score: number;
  feedback?: string;
  transcript: Array<{ role: string; text: string }>;
  created_at?: string;
}

interface ChatHistoryItem {
  id: number;
  query: string;
  response: string;
  sources: Array<{ name?: string; snippet?: string }>;
  created_at?: string;
}

interface HistoryPayload {
  user: HistoryUser;
  tables: Record<string, number>;
  resumes: ResumeHistoryItem[];
  interviews: InterviewHistoryItem[];
  chats: ChatHistoryItem[];
}

export default function DatabasePage() {
  const [data, setData] = useState<HistoryPayload | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');
  const [needsLogin, setNeedsLogin] = useState(false);

  const loadHistory = async () => {
    setLoading(true);
    setError('');
    setNeedsLogin(false);
    const token = localStorage.getItem('cc_token');
    if (!token) {
      setNeedsLogin(true);
      setLoading(false);
      return;
    }

    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
      const response = await fetch(`${apiUrl}/api/history/`, {
        headers: { Authorization: `Bearer ${token}` }
      });
      const payload = await response.json();
      if (!response.ok) {
        if (response.status === 401) {
          localStorage.removeItem('cc_token');
          localStorage.removeItem('cc_user');
          setData(null);
          setNeedsLogin(true);
          return;
        }
        throw new Error(payload.detail || 'Database history could not be loaded.');
      }
      setData(payload as HistoryPayload);
    } catch (err) {
      setError(err instanceof Error ? err.message : 'Database history could not be loaded.');
    } finally {
      setLoading(false);
    }
  };

  useEffect(() => {
    loadHistory();
  }, []);

  return (
    <main>
      <SiteNav />
      <section className="mx-auto max-w-7xl px-5 py-16">
        <div className="mb-8 flex flex-wrap items-end justify-between gap-5">
          <div className="space-y-3">
            <p className="text-sm uppercase tracking-[0.3em] text-sky-600">Database history</p>
            <h1 className="text-4xl font-semibold text-slate-950">Database</h1>
            <p className="max-w-2xl text-sm leading-7 text-slate-600">Your saved resume analyses, mock interviews, and chatbot questions from the connected database.</p>
          </div>
          <button onClick={loadHistory} disabled={loading} className="rounded-full bg-slate-900 px-5 py-3 text-sm font-semibold text-white transition hover:bg-slate-800 disabled:opacity-60">
            {loading ? 'Refreshing...' : 'Refresh'}
          </button>
        </div>

        {needsLogin ? (
          <div className="rounded-3xl border border-slate-200 bg-white p-8 shadow-soft">
            <p className="text-lg font-semibold text-slate-950">Log in to view saved database history.</p>
            <p className="mt-2 text-sm text-slate-600">Once you sign in, new resume uploads, chats, and completed interviews will appear here.</p>
            <Link href="/login" className="mt-6 inline-flex rounded-full bg-sky-600 px-5 py-3 text-sm font-semibold text-white transition hover:bg-sky-700">
              Log in
            </Link>
          </div>
        ) : error ? (
          <div className="rounded-3xl border border-rose-200 bg-rose-50 p-6 text-sm text-rose-700">{error}</div>
        ) : loading ? (
          <div className="rounded-3xl border border-slate-200 bg-white p-8 text-sm text-slate-600 shadow-soft">Loading database history...</div>
        ) : data ? (
          <div className="space-y-8">
            <div className="grid gap-4 md:grid-cols-4">
              {Object.entries(data.tables).map(([table, count]) => (
                <div key={table} className="rounded-3xl border border-slate-200 bg-white p-5 shadow-soft">
                  <p className="text-xs font-semibold uppercase tracking-[0.24em] text-slate-400">{table.replace('_', ' ')}</p>
                  <p className="mt-3 text-3xl font-semibold text-slate-950">{count}</p>
                </div>
              ))}
            </div>

            <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
              <div className="flex flex-wrap items-center justify-between gap-4">
                <div>
                  <p className="text-sm uppercase tracking-[0.24em] text-slate-400">Current user</p>
                  <h2 className="mt-2 text-2xl font-semibold text-slate-950">{data.user.name}</h2>
                </div>
                <p className="text-sm text-slate-500">{data.user.email}</p>
              </div>
            </div>

            <HistorySection title="Resume uploads" count={data.resumes.length}>
              {data.resumes.length ? data.resumes.map((resume) => <ResumeRow key={resume.id} resume={resume} />) : <EmptyState text="No resume uploads saved yet." />}
            </HistorySection>

            <HistorySection title="Mock interviews" count={data.interviews.length}>
              {data.interviews.length ? data.interviews.map((interview) => <InterviewRow key={interview.id} interview={interview} />) : <EmptyState text="No completed mock interviews saved yet." />}
            </HistorySection>

            <HistorySection title="Chat history" count={data.chats.length}>
              {data.chats.length ? data.chats.map((chat) => <ChatRow key={chat.id} chat={chat} />) : <EmptyState text="No chatbot questions saved yet." />}
            </HistorySection>
          </div>
        ) : null}
      </section>
    </main>
  );
}

function HistorySection({ title, count, children }: { title: string; count: number; children: React.ReactNode }) {
  return (
    <section className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
      <div className="mb-5 flex items-center justify-between gap-4">
        <h2 className="text-xl font-semibold text-slate-950">{title}</h2>
        <span className="rounded-full bg-slate-100 px-3 py-1 text-xs font-semibold text-slate-600">{count}</span>
      </div>
      <div className="space-y-4">{children}</div>
    </section>
  );
}

function ResumeRow({ resume }: { resume: ResumeHistoryItem }) {
  return (
    <article className="rounded-2xl border border-slate-100 bg-slate-50 p-5">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <p className="font-semibold text-slate-950">{resume.file_name}</p>
          <p className="mt-1 text-xs text-slate-500">{resume.role_selected || 'Role not selected'} | {formatDate(resume.uploaded_at)}</p>
        </div>
        <span className={`rounded-full px-3 py-1 text-sm font-semibold ${scoreClass(resume.score)}`}>{resume.score}/100</span>
      </div>
      <ChipList items={resume.skills.slice(0, 10)} empty="No skills detected." />
    </article>
  );
}

function InterviewRow({ interview }: { interview: InterviewHistoryItem }) {
  return (
    <article className="rounded-2xl border border-slate-100 bg-slate-50 p-5">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <div>
          <p className="font-semibold text-slate-950">{interview.role}</p>
          <p className="mt-1 text-xs text-slate-500">{formatDate(interview.created_at)} | {interview.transcript.length} transcript items</p>
        </div>
        <span className={`rounded-full px-3 py-1 text-sm font-semibold ${scoreClass(interview.score)}`}>{interview.score}/100</span>
      </div>
      {interview.feedback ? <p className="mt-3 text-sm leading-6 text-slate-700">{interview.feedback}</p> : null}
    </article>
  );
}

function ChatRow({ chat }: { chat: ChatHistoryItem }) {
  return (
    <article className="rounded-2xl border border-slate-100 bg-slate-50 p-5">
      <div className="flex flex-wrap items-start justify-between gap-4">
        <p className="font-semibold text-slate-950">{chat.query}</p>
        <p className="text-xs text-slate-500">{formatDate(chat.created_at)}</p>
      </div>
      <p className="mt-3 line-clamp-3 text-sm leading-6 text-slate-700">{chat.response}</p>
      {chat.sources.length ? <p className="mt-3 text-xs font-semibold text-sky-700">{chat.sources.length} source{chat.sources.length === 1 ? '' : 's'}</p> : null}
    </article>
  );
}

function ChipList({ items, empty }: { items: string[]; empty: string }) {
  if (!items.length) return <p className="mt-3 text-sm text-slate-500">{empty}</p>;
  return (
    <div className="mt-4 flex flex-wrap gap-2">
      {items.map((item) => (
        <span key={item} className="rounded-full bg-sky-100 px-3 py-1 text-xs font-semibold text-sky-700">{item}</span>
      ))}
    </div>
  );
}

function EmptyState({ text }: { text: string }) {
  return <p className="rounded-2xl bg-slate-50 p-5 text-sm text-slate-500">{text}</p>;
}

function formatDate(value?: string) {
  if (!value) return 'Not dated';
  return new Intl.DateTimeFormat('en', {
    dateStyle: 'medium',
    timeStyle: 'short'
  }).format(new Date(value));
}

function scoreClass(score: number) {
  if (score >= 75) return 'bg-green-100 text-green-700';
  if (score >= 55) return 'bg-yellow-100 text-yellow-800';
  return 'bg-rose-100 text-rose-700';
}
