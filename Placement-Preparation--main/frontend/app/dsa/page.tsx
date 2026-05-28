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
  video_links?: Array<{ title: string; url: string; source: string }>;
}

const topics = [
  'Arrays',
  'Strings',
  'Recursion',
  'Backtracking',
  'Linked List',
  'Stack',
  'Queue',
  'Trees',
  'BST',
  'Heap',
  'Graph',
  'Greedy',
  'DP',
  'Trie',
  'Hashing',
  'Bit Manipulation',
  'Sliding Window',
  'Two Pointers',
  'Binary Search'
];

export default function DSAListPage() {
  const [questions, setQuestions] = useState<DSAQuestion[]>([]);
  const [selectedTopic, setSelectedTopic] = useState('Arrays');
  const [loading, setLoading] = useState(true);
  const [error, setError] = useState('');

  useEffect(() => {
    const loadQuestions = async () => {
      setLoading(true);
      setError('');
      try {
        const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
        const res = await fetch(`${apiUrl}/api/dsa`, {
          headers: { 'Content-Type': 'application/json' }
        });
        if (!res.ok) {
          throw new Error('Could not load questions');
        }
        const data = await res.json();
        setQuestions(Array.isArray(data) ? data : data.items || []);
      } catch (err) {
        console.error('Failed to load DSA questions:', err);
        setError('Start the backend, then refresh this page.');
      } finally {
        setLoading(false);
      }
    };
    loadQuestions();
  }, []);

  const filtered = questions.filter((q) => q.topic === selectedTopic);
  const topicVideos = filtered.flatMap((q) => q.video_links || []);
  const uniqueVideos = topicVideos.filter((video, index, list) => list.findIndex((item) => item.url === video.url) === index);

  return (
    <main>
      <SiteNav />
      <section className="mx-auto max-w-7xl px-5 py-20">
        <div className="mb-12 space-y-3">
          <p className="text-sm uppercase tracking-[0.3em] text-sky-600">Master coding patterns</p>
          <h1 className="text-4xl font-semibold text-slate-950">DSA Practice Questions</h1>
          <p className="max-w-2xl text-sm leading-7 text-slate-600">Master 150+ essential data structure and algorithm problems organized by topic with detailed explanations and solutions.</p>
        </div>
        <div className="grid gap-8 lg:grid-cols-[300px_1fr]">
          <div className="h-fit space-y-5 lg:sticky lg:top-24">
            <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
              <p className="mb-4 text-sm uppercase tracking-[0.3em] text-slate-400">Topics</p>
              <div className="space-y-2">
                {topics.map((topic) => (
                  <button key={topic} onClick={() => setSelectedTopic(topic)} className={`w-full rounded-2xl px-4 py-3 text-left text-sm font-medium transition ${selectedTopic === topic ? 'bg-sky-100 text-sky-700' : 'bg-slate-50 text-slate-600 hover:bg-slate-100'}`}>
                    {topic}
                  </button>
                ))}
              </div>
            </div>
            <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
              <p className="mb-4 text-sm uppercase tracking-[0.3em] text-slate-400">DSA Videos</p>
              <div className="space-y-3">
                {uniqueVideos.length > 0 ? (
                  uniqueVideos.map((video) => (
                    <a key={video.url} href={video.url} target="_blank" rel="noreferrer" className="block rounded-2xl bg-slate-50 px-4 py-3 text-sm transition hover:bg-sky-50">
                      <span className="block font-semibold text-slate-900">{video.title}</span>
                      <span className="mt-1 block text-xs text-sky-700">{video.source}</span>
                    </a>
                  ))
                ) : (
                  <p className="text-sm leading-6 text-slate-500">Video links will appear here for topics that have resources.</p>
                )}
              </div>
            </div>
          </div>
          <div className="space-y-4">
            {loading ? (
              <p className="text-slate-500">Loading questions...</p>
            ) : error ? (
              <p className="rounded-2xl bg-red-50 p-4 text-sm text-red-700">{error}</p>
            ) : filtered.length === 0 ? (
              <p className="text-slate-500">No questions available for {selectedTopic} yet.</p>
            ) : (
              filtered.map((q) => (
                <motion.div key={q.id} whileHover={{ y: -2 }} className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft transition hover:shadow-md">
                  <div className="flex flex-wrap items-start justify-between gap-4">
                    <div className="flex-1">
                      <Link href={`/dsa/${q.slug}`} className="block">
                        <h3 className="text-lg font-semibold text-slate-950 hover:text-sky-600">{q.title}</h3>
                      </Link>
                      <p className="mt-2 text-sm text-slate-600">{q.topic}</p>
                    </div>
                    <div className="inline-flex rounded-full bg-slate-100 px-3 py-1 text-xs font-semibold" style={{ backgroundColor: q.difficulty === 'Easy' ? '#dcfce7' : q.difficulty === 'Medium' ? '#fef08a' : '#fee2e2', color: q.difficulty === 'Easy' ? '#16a34a' : q.difficulty === 'Medium' ? '#ca8a04' : '#dc2626' }}>
                      {q.difficulty}
                    </div>
                  </div>
                  <Link href={`/dsa/${q.slug}`} className="mt-4 inline-flex items-center gap-2 text-sm font-semibold text-sky-600 hover:text-sky-700">
                    View solution <span aria-hidden="true">→</span>
                  </Link>
                </motion.div>
              ))
            )}
          </div>
        </div>
      </section>
    </main>
  );
}
