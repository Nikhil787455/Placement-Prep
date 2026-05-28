'use client';
import { useState, useEffect } from 'react';
import Link from 'next/link';
import { motion } from 'framer-motion';
import { SiteNav } from '@/components/site-nav';

interface DSAQuestion {
  id: number;
  slug: string;
  title: string;
  topic: string;
  difficulty: string;
  statement: string;
  examples: Array<{ input: string; output: string }>;
  constraints: string;
  hints: string[];
  solution: string;
  sample_code: string;
  video_links?: Array<{ title: string; url: string; source: string }>;
}

interface DSATestResult {
  name: string;
  input: string;
  expected: unknown;
  actual: unknown;
  passed: boolean;
  error?: string | null;
}

interface DSARunResult {
  success: boolean;
  mode: 'run' | 'submit';
  passed: number;
  total: number;
  output: string;
  user_output?: string;
  tests: DSATestResult[];
}

export default function DSADetailPage({ params }: { params: { slug: string } }) {
  const [question, setQuestion] = useState<DSAQuestion | null>(null);
  const [code, setCode] = useState('');
  const [output, setOutput] = useState('');
  const [loading, setLoading] = useState(true);
  const [runLoading, setRunLoading] = useState(false);
  const [submitLoading, setSubmitLoading] = useState(false);
  const [error, setError] = useState('');

  useEffect(() => {
    const loadQuestion = async () => {
      setError('');
      try {
        const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
        const res = await fetch(`${apiUrl}/api/dsa/${params.slug}`);
        if (!res.ok) {
          throw new Error('Question not found');
        }
        const data = await res.json();
        setQuestion(data);
        setCode(data.sample_code);
      } catch (err) {
        console.error('Failed to load question:', err);
        setError('Question could not be loaded. Make sure the backend is running.');
      } finally {
        setLoading(false);
      }
    };
    loadQuestion();
  }, [params.slug]);

  const handleRunCode = async () => {
    await executeQuestionCode('run');
  };

  const handleSubmitCode = async () => {
    await executeQuestionCode('submit');
  };

  const executeQuestionCode = async (mode: 'run' | 'submit') => {
    if (!question || !code.trim()) return;
    const setLoadingState = mode === 'run' ? setRunLoading : setSubmitLoading;
    setLoadingState(true);
    setOutput('');
    setError('');
    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
      const res = await fetch(`${apiUrl}/api/dsa/${question.slug}/${mode}`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ code })
      });
      const data = await res.json();
      if (!res.ok) {
        throw new Error(data.detail || 'Could not run this solution.');
      }
      setOutput(formatRunResult(data));
    } catch (err) {
      setOutput(err instanceof Error ? err.message : 'Error running code. Make sure the backend is running.');
    } finally {
      setLoadingState(false);
    }
  };

  if (loading) return <div className="mx-auto max-w-7xl px-5 py-20 text-slate-500">Loading question...</div>;
  if (error) return <div className="mx-auto max-w-7xl px-5 py-20 text-red-600">{error}</div>;
  if (!question) return <div className="mx-auto max-w-7xl px-5 py-20 text-slate-500">Question not found</div>;

  return (
    <main>
      <SiteNav />
      <section className="mx-auto max-w-7xl px-5 py-20">
        <div className="grid gap-8 lg:grid-cols-2">
          <div className="space-y-8">
            <div className="space-y-4">
              <div className="flex flex-wrap items-center justify-between gap-4">
                <h1 className="text-3xl font-semibold text-slate-950">{question.title}</h1>
                <span className={`rounded-full px-4 py-2 text-xs font-semibold ${question.difficulty === 'Easy' ? 'bg-green-100 text-green-700' : question.difficulty === 'Medium' ? 'bg-yellow-100 text-yellow-700' : 'bg-red-100 text-red-700'}`}>
                  {question.difficulty}
                </span>
              </div>
              <p className="text-sm font-semibold uppercase tracking-[0.24em] text-slate-500">{question.topic}</p>
            </div>
            <div className="rounded-3xl border border-slate-200 bg-white p-8 shadow-soft space-y-6">
              <div>
                <h2 className="mb-3 text-lg font-semibold text-slate-950">Problem Statement</h2>
                <p className="leading-7 text-slate-700">{question.statement}</p>
              </div>
              <div>
                <h2 className="mb-3 text-lg font-semibold text-slate-950">Examples</h2>
                <div className="space-y-3">
                  {question.examples.map((example, index) => (
                    <div key={index} className="rounded-2xl bg-slate-50 p-4 font-mono text-sm">
                      <p className="text-slate-600">Input: {example.input}</p>
                      <p className="text-slate-900">Output: {example.output}</p>
                    </div>
                  ))}
                </div>
              </div>
              <div>
                <h2 className="mb-3 text-lg font-semibold text-slate-950">Constraints</h2>
                <p className="rounded-2xl bg-slate-50 p-4 text-sm leading-7 text-slate-700">{question.constraints}</p>
              </div>
              <div>
                <h2 className="mb-3 text-lg font-semibold text-slate-950">Hints</h2>
                <ul className="space-y-2">
                  {question.hints.map((hint, index) => (
                    <li key={index} className="flex gap-3 text-sm text-slate-700">
                      <span className="font-semibold text-sky-600">{index + 1}.</span> {hint}
                    </li>
                  ))}
                </ul>
              </div>
              <div>
                <h2 className="mb-3 text-lg font-semibold text-slate-950">Solution Approach</h2>
                <p className="rounded-2xl bg-sky-50 p-4 text-sm leading-7 text-slate-700">{question.solution}</p>
              </div>
              {question.video_links && question.video_links.length > 0 && (
                <div>
                  <h2 className="mb-3 text-lg font-semibold text-slate-950">DSA Videos</h2>
                  <div className="grid gap-3 sm:grid-cols-2">
                    {question.video_links.map((video) => (
                      <a key={video.url} href={video.url} target="_blank" rel="noreferrer" className="rounded-2xl border border-slate-200 bg-white p-4 text-sm transition hover:border-sky-200 hover:bg-sky-50">
                        <span className="block font-semibold text-slate-950">{video.title}</span>
                        <span className="mt-2 block text-xs font-medium text-sky-700">{video.source}</span>
                      </a>
                    ))}
                  </div>
                </div>
              )}
            </div>
          </div>
          <div className="space-y-6 h-fit sticky top-20">
            <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft space-y-4">
              <h2 className="text-lg font-semibold text-slate-950">Code Editor</h2>
              <textarea value={code} onChange={(e) => setCode(e.target.value)} className="w-full rounded-2xl border border-slate-200 bg-slate-950 p-4 font-mono text-xs text-slate-50 focus:outline-none focus:ring-2 focus:ring-sky-500" rows={12} />
              <div className="flex gap-3">
                <button onClick={handleRunCode} disabled={runLoading || submitLoading || !code.trim()} className="flex-1 rounded-full bg-sky-600 px-4 py-3 text-sm font-semibold text-white transition hover:bg-sky-700 disabled:opacity-60">
                  {runLoading ? 'Running…' : 'Run Code'}
                </button>
                <button onClick={handleSubmitCode} disabled={runLoading || submitLoading || !code.trim()} className="flex-1 rounded-full border border-slate-200 bg-white px-4 py-3 text-sm font-semibold text-slate-900 transition hover:bg-slate-50 disabled:opacity-60">
                  {submitLoading ? 'Submitting…' : 'Submit'}
                </button>
              </div>
            </div>
            {output && (
              <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
                <h2 className="mb-3 text-sm font-semibold uppercase tracking-[0.3em] text-slate-600">Output</h2>
                <pre className="rounded-2xl bg-slate-950 p-4 font-mono text-xs text-slate-50 overflow-auto">{output}</pre>
              </div>
            )}
          </div>
        </div>
      </section>
    </main>
  );
}

function formatRunResult(data: DSARunResult): string {
  const lines = [
    data.output || `${data.passed}/${data.total} test cases passed.`
  ];

  if (data.user_output?.trim()) {
    lines.push('', 'Program output:', data.user_output.trim());
  }

  if (data.tests?.length) {
    lines.push('', 'Test results:');
    data.tests.forEach((test, index) => {
      lines.push(`${test.passed ? 'PASS' : 'FAIL'} ${index + 1}. ${test.input}`);
      lines.push(`Expected: ${formatValue(test.expected)}`);
      lines.push(`Actual: ${formatValue(test.actual)}`);
      if (test.error) {
        lines.push(`Error: ${test.error}`);
      }
      if (index < data.tests.length - 1) {
        lines.push('');
      }
    });
  }

  return lines.join('\n');
}

function formatValue(value: unknown): string {
  if (typeof value === 'string') return value;
  try {
    return JSON.stringify(value);
  } catch {
    return String(value);
  }
}
