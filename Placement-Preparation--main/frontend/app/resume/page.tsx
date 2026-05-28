'use client';
import { useState } from 'react';
import { SiteNav } from '@/components/site-nav';

interface ResumeAnalysis {
  id?: number;
  file_name?: string;
  uploaded_at?: string;
  score: number;
  skills?: string[];
  education?: string[];
  projects?: string[];
  experience?: string[];
  certifications?: string[];
  keywords?: string[];
  suggestions?: {
    strengths?: string[] | string;
    weaknesses?: string[] | string;
    missing_skills?: string[] | string;
    learning_roadmap?: string;
    ats_improvement?: string;
    matched_keywords?: string[];
    score_breakdown?: Record<string, number>;
  };
}

export default function ResumePage() {
  const [file, setFile] = useState<File | null>(null);
  const [role, setRole] = useState('SDE');
  const [uploading, setUploading] = useState(false);
  const [result, setResult] = useState<ResumeAnalysis | null>(null);
  const [error, setError] = useState('');

  const handleUpload = async () => {
    if (!file) return;
    setUploading(true);
    setError('');
    setResult(null);
    const token = localStorage.getItem('cc_token');
    if (!token) {
      setError('Log in first so the resume analysis can be saved to your database history.');
      setUploading(false);
      return;
    }
    const formData = new FormData();
    formData.append('file', file);
    formData.append('role', role);
    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
      const res = await fetch(`${apiUrl}/api/resume/upload`, {
        method: 'POST',
        headers: { Authorization: `Bearer ${token}` },
        body: formData
      });
      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.detail || 'Resume analysis failed');
      }
      setResult(data);
      localStorage.setItem('cc_latest_resume', JSON.stringify(data));
    } catch (err) {
      console.error('Upload failed:', err);
      setError(err instanceof Error ? err.message : 'Resume analysis failed. Try a text-based PDF, DOCX, or TXT file.');
    } finally {
      setUploading(false);
    }
  };

  const strengths = toList(result?.suggestions?.strengths);
  const weaknesses = toList(result?.suggestions?.weaknesses);
  const missingSkills = toList(result?.suggestions?.missing_skills);
  const matchedKeywords = result?.suggestions?.matched_keywords || [];
  const breakdown = result?.suggestions?.score_breakdown || {};

  return (
    <main>
      <SiteNav />
      <section className="mx-auto max-w-7xl px-5 py-20">
        <div className="mb-12 space-y-3">
          <p className="text-sm uppercase tracking-[0.3em] text-sky-600">Get instant insights</p>
          <h1 className="text-4xl font-semibold text-slate-950">Resume Analyzer</h1>
          <p className="max-w-2xl text-sm leading-7 text-slate-600">Upload your resume and get ATS score, skill gaps, strengths, and a personalized learning roadmap.</p>
        </div>
        <div className="grid gap-8 lg:grid-cols-2">
          <div className="rounded-3xl border border-slate-200 bg-white p-8 shadow-soft space-y-6">
            <div>
              <label className="mb-3 block text-sm font-semibold text-slate-900">Target role</label>
              <select value={role} onChange={(e) => setRole(e.target.value)} className="w-full rounded-2xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-900 outline-none focus:ring-2 focus:ring-sky-500">
                <option value="SDE">Software Development Engineer (SDE)</option>
                <option value="Frontend Developer">Frontend Developer</option>
                <option value="Backend Developer">Backend Developer</option>
                <option value="Data Analyst">Data Analyst</option>
                <option value="ML Engineer">ML Engineer</option>
              </select>
            </div>
            <div>
              <label className="mb-3 block text-sm font-semibold text-slate-900">Upload resume</label>
              <input
                type="file"
                onChange={(e) => setFile(e.target.files?.[0] || null)}
                accept=".pdf,.docx,.doc,.txt"
                className="w-full rounded-2xl border-2 border-dashed border-slate-300 bg-slate-50 px-4 py-6 text-sm text-slate-600 focus:outline-none"
              />
            </div>
            <button onClick={handleUpload} disabled={!file || uploading} className="w-full rounded-full bg-sky-600 px-6 py-3 text-sm font-semibold text-white shadow-lg transition hover:bg-sky-700 disabled:opacity-60">
              {uploading ? 'Analyzing…' : 'Analyze resume'}
            </button>
            {error && <p className="rounded-2xl bg-red-50 p-4 text-sm text-red-700">{error}</p>}
          </div>
          {result && (
            <div className="space-y-6">
              <div className="rounded-3xl border border-slate-200 bg-white p-8 shadow-soft">
                <p className="mb-4 text-sm uppercase tracking-[0.3em] text-slate-500">ATS score</p>
                <p className={`text-5xl font-semibold ${result.score >= 75 ? 'text-green-600' : result.score >= 55 ? 'text-yellow-600' : 'text-red-600'}`}>{result.score}</p>
                <p className="mt-2 text-sm text-slate-600">out of 100</p>
                <div className="mt-6 grid gap-3 sm:grid-cols-2">
                  {Object.entries(breakdown)
                    .filter(([key]) => key !== 'total')
                    .map(([key, value]) => (
                      <div key={key} className="rounded-2xl bg-slate-50 p-3">
                        <p className="text-xs uppercase tracking-[0.18em] text-slate-400">{key.replace('_', ' ')}</p>
                        <p className="mt-1 text-sm font-semibold text-slate-900">{value}</p>
                      </div>
                    ))}
                </div>
              </div>
              <div className="rounded-3xl border border-slate-200 bg-white p-8 shadow-soft space-y-4">
                <div>
                  <p className="font-semibold text-slate-900">Strengths</p>
                  <List items={strengths} />
                </div>
                <div>
                  <p className="font-semibold text-slate-900">Matched role keywords</p>
                  <ChipList items={matchedKeywords} empty="No exact target-role keywords detected yet." />
                </div>
                <div>
                  <p className="font-semibold text-slate-900">Detected skills</p>
                  <ChipList items={result.skills || []} empty="No technical skills detected." />
                </div>
                <div>
                  <p className="font-semibold text-slate-900">Missing skills / keywords</p>
                  <ChipList items={missingSkills} empty="No major missing keywords for this role." tone="warn" />
                </div>
                <div>
                  <p className="font-semibold text-slate-900">Areas to improve</p>
                  <List items={weaknesses} />
                </div>
                <div>
                  <p className="font-semibold text-slate-900">Recommended actions</p>
                  <p className="mt-2 text-sm leading-7 text-slate-600">{result.suggestions?.ats_improvement}</p>
                </div>
                <div>
                  <p className="font-semibold text-slate-900">Learning roadmap</p>
                  <p className="mt-2 text-sm leading-7 text-slate-600">{result.suggestions?.learning_roadmap}</p>
                </div>
              </div>
            </div>
          )}
        </div>
      </section>
    </main>
  );
}

function toList(value?: string[] | string): string[] {
  if (!value) return [];
  if (Array.isArray(value)) return value;
  return value.split(/[,;]\s*/).filter(Boolean);
}

function List({ items }: { items: string[] }) {
  if (!items.length) {
    return <p className="mt-2 text-sm text-slate-500">No items found yet.</p>;
  }
  return (
    <ul className="mt-2 space-y-2">
      {items.map((item) => (
        <li key={item} className="flex gap-3 text-sm leading-6 text-slate-600">
          <span className="text-sky-600">•</span> {item}
        </li>
      ))}
    </ul>
  );
}

function ChipList({ items, empty, tone = 'default' }: { items: string[]; empty: string; tone?: 'default' | 'warn' }) {
  if (!items.length) {
    return <p className="mt-2 text-sm text-slate-500">{empty}</p>;
  }
  return (
    <div className="mt-3 flex flex-wrap gap-2">
      {items.map((item) => (
        <span key={item} className={`rounded-full px-3 py-1 text-xs font-semibold ${tone === 'warn' ? 'bg-yellow-100 text-yellow-800' : 'bg-sky-100 text-sky-700'}`}>
          {item}
        </span>
      ))}
    </div>
  );
}
