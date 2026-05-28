'use client';
import { useState, useEffect } from 'react';
import { SiteNav } from '@/components/site-nav';

interface ContentUnit {
  id: number;
  subject: string;
  unit: string;
  title: string;
  overview: string;
  topics: string[];
  definitions: Array<{ term: string; definition: string }>;
  formulas: Array<{ name: string; formula: string }>;
  interview_questions: Array<{ question: string; answer: string }>;
  revision_notes: string;
  practice_prompts: string[];
  detailed_sections?: Array<{ heading: string; body: string }>;
}

export default function ContentUnitPage({ params }: { params: { subject: string; unit: string } }) {
  const [content, setContent] = useState<ContentUnit | null>(null);
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const loadContent = async () => {
      setError('');
      try {
        const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
        const res = await fetch(`${apiUrl}/api/library/${params.subject}/${params.unit}`);
        if (!res.ok) {
          throw new Error('Content not found');
        }
        const data = await res.json();
        setContent(normalizeContent(data));
      } catch (err) {
        console.error('Failed to load content:', err);
        setError('This unit could not be loaded. Please check that the backend is running.');
      } finally {
        setLoading(false);
      }
    };
    loadContent();
  }, [params.subject, params.unit]);

  if (loading) return <div className="mx-auto max-w-7xl px-5 py-20 text-slate-500">Loading content...</div>;
  if (error) return <div className="mx-auto max-w-7xl px-5 py-20 text-red-600">{error}</div>;
  if (!content) return <div className="mx-auto max-w-7xl px-5 py-20 text-slate-500">Content not found</div>;

  const topics = content.topics || [];
  const definitions = content.definitions || [];
  const formulas = content.formulas || [];
  const questions = content.interview_questions || [];
  const prompts = content.practice_prompts || [];
  const details = content.detailed_sections || [];

  return (
    <main>
      <SiteNav />
      <section className="mx-auto max-w-7xl px-5 py-20">
        <div className="mb-8 space-y-3">
          <p className="text-sm uppercase tracking-[0.3em] text-slate-500">{content.subject}</p>
          <h1 className="text-4xl font-semibold text-slate-950">{content.title}</h1>
        </div>
        <div className="grid gap-8 lg:grid-cols-3">
          <div className="lg:col-span-2 space-y-8">
            <div className="rounded-3xl border border-slate-200 bg-white p-8 shadow-soft">
              <h2 className="mb-4 text-2xl font-semibold text-slate-950">Overview</h2>
              <p className="mb-6 leading-7 text-slate-700">{content.overview}</p>
              <div className="grid gap-6 md:grid-cols-2">
                <div>
                  <p className="mb-3 font-semibold text-slate-900">Key Topics</p>
                  <ul className="space-y-2">
                    {topics.map((topic, i) => (
                      <li key={i} className="flex gap-3 text-sm text-slate-600">
                        <span className="text-sky-600">•</span> {topic}
                      </li>
                    ))}
                  </ul>
                </div>
              </div>
            </div>
            {details.length > 0 && (
              <div className="rounded-3xl border border-slate-200 bg-white p-8 shadow-soft">
                <h2 className="mb-6 text-2xl font-semibold text-slate-950">Full Unit Notes</h2>
                <div className="space-y-6">
                  {details.map((item, i) => (
                    <article key={i} className="rounded-2xl bg-slate-50 p-5">
                      <h3 className="text-base font-semibold text-slate-950">{item.heading}</h3>
                      <p className="mt-3 text-sm leading-7 text-slate-700">{item.body}</p>
                    </article>
                  ))}
                </div>
              </div>
            )}
            {definitions.length > 0 && (
              <div className="rounded-3xl border border-slate-200 bg-white p-8 shadow-soft">
                <h2 className="mb-6 text-2xl font-semibold text-slate-950">Key Definitions</h2>
                <div className="space-y-4">
                  {definitions.map((item, i) => (
                    <div key={i} className="border-l-4 border-sky-500 pl-4">
                      <p className="font-semibold text-slate-950">{item.term}</p>
                      <p className="mt-2 text-sm text-slate-600">{item.definition}</p>
                    </div>
                  ))}
                </div>
              </div>
            )}
            {formulas.length > 0 && (
              <div className="rounded-3xl border border-slate-200 bg-white p-8 shadow-soft">
                <h2 className="mb-6 text-2xl font-semibold text-slate-950">Important Formulas</h2>
                <div className="space-y-4">
                  {formulas.map((item, i) => (
                    <div key={i} className="rounded-2xl bg-slate-50 p-4">
                      <p className="font-semibold text-slate-900">{item.name}</p>
                      <code className="mt-2 block font-mono text-sm text-slate-700">{item.formula}</code>
                    </div>
                  ))}
                </div>
              </div>
            )}
            {questions.length > 0 && (
              <div className="rounded-3xl border border-slate-200 bg-white p-8 shadow-soft">
                <h2 className="mb-6 text-2xl font-semibold text-slate-950">Interview Questions</h2>
                <div className="space-y-4">
                  {questions.map((item, i) => (
                    <details key={i} className="rounded-2xl bg-slate-50 p-4 cursor-pointer">
                      <summary className="font-semibold text-slate-900 hover:text-sky-600">{item.question}</summary>
                      <p className="mt-3 text-sm text-slate-700">{item.answer}</p>
                    </details>
                  ))}
                </div>
              </div>
            )}
          </div>
          <aside className="space-y-6">
            <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft h-fit sticky top-24">
              <p className="mb-4 font-semibold text-slate-900">Quick Revision</p>
              <p className="text-xs leading-6 text-slate-600">{content.revision_notes}</p>
              <div className="mt-6 space-y-3">
                <p className="font-semibold text-slate-900">Practice Prompts</p>
                {prompts.map((prompt, i) => (
                  <button key={i} className="w-full rounded-2xl bg-slate-50 px-4 py-3 text-left text-xs text-slate-700 transition hover:bg-sky-50 hover:text-sky-700">
                    {prompt}
                  </button>
                ))}
              </div>
            </div>
            </aside>
        </div>
      </section>
    </main>
  );
}

function normalizeContent(data: Partial<ContentUnit>): ContentUnit {
  return {
    id: data.id || 0,
    subject: data.subject || 'Library',
    unit: data.unit || 'Unit',
    title: data.title || data.unit || 'Study Unit',
    overview: data.overview || 'Detailed notes are being prepared for this unit.',
    topics: data.topics || [],
    definitions: data.definitions || [],
    formulas: data.formulas || [],
    interview_questions: data.interview_questions || [],
    revision_notes: data.revision_notes || 'Revise the core definitions, examples, and interview questions.',
    practice_prompts: data.practice_prompts || [],
    detailed_sections: data.detailed_sections || []
  };
}
