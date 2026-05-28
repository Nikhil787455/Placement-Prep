'use client';
import { useState } from 'react';
import { SiteNav } from '@/components/site-nav';

export default function ChatPage() {
  const [messages, setMessages] = useState<Array<{ role: string; text: string }>>([]);
  const [query, setQuery] = useState('');
  const [loading, setLoading] = useState(false);

  const sendQuery = async (text = query) => {
    const cleanQuery = text.trim();
    if (!cleanQuery || loading) return;
    setMessages((prev) => [...prev, { role: 'user', text: cleanQuery }]);
    setQuery('');
    setLoading(true);
    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
      const token = localStorage.getItem('cc_token');
      const headers: Record<string, string> = { 'Content-Type': 'application/json' };
      if (token) headers.Authorization = `Bearer ${token}`;
      const res = await fetch(`${apiUrl}/api/chat/ask`, {
        method: 'POST',
        headers,
        body: JSON.stringify({ query: cleanQuery })
      });
      if (!res.ok) {
        throw new Error('Chat request failed');
      }
      const data = await res.json();
      setMessages((prev) => [...prev, { role: 'assistant', text: data.response || 'I could not prepare an answer for that yet.' }]);
    } catch (err) {
      setMessages((prev) => [...prev, { role: 'assistant', text: 'I could not reach the chatbot API. Make sure the backend is running on port 8000.' }]);
    } finally {
      setLoading(false);
    }
  };

  const suggestedQueries = [
    'What is binary search?',
    'Explain deadlock in OS',
    'What is normalization in DBMS?',
    'How does virtual DOM work?'
  ];

  return (
    <main>
      <SiteNav />
      <section className="mx-auto max-w-7xl px-5 py-20">
        <div className="mb-8 space-y-3">
          <p className="text-sm uppercase tracking-[0.3em] text-sky-600">24/7 technical support</p>
          <h1 className="text-4xl font-semibold text-slate-950">Doubt Solver Chatbot</h1>
          <p className="max-w-2xl text-sm leading-7 text-slate-600">Ask technical questions about DSA, DBMS, OS, Networks, and more. Get instant, accurate answers grounded in course content.</p>
        </div>
        <div className="grid gap-8 lg:grid-cols-3">
          <div className="lg:col-span-2 rounded-3xl border border-slate-200 bg-white p-8 shadow-soft flex flex-col h-96">
            <div className="flex-1 overflow-auto mb-6 space-y-4">
              {messages.length === 0 ? (
                <p className="text-center text-slate-500 pt-12">Start by asking a question or pick a suggestion below.</p>
              ) : (
                messages.map((msg, i) => (
                  <div key={i} className={`flex ${msg.role === 'user' ? 'justify-end' : 'justify-start'}`}>
                    <div className={`max-w-[85%] whitespace-pre-wrap rounded-2xl px-4 py-3 text-sm leading-6 ${msg.role === 'user' ? 'bg-sky-600 text-white' : 'bg-slate-100 text-slate-900'}`}>
                      {msg.text}
                    </div>
                  </div>
                ))
              )}
              {loading && <p className="text-slate-500 text-sm">Thinking…</p>}
            </div>
            <div className="flex gap-3">
              <input value={query} onChange={(e) => setQuery(e.target.value)} onKeyDown={(e) => e.key === 'Enter' && sendQuery()} type="text" placeholder="Ask a question…" className="flex-1 rounded-full border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-900 outline-none focus:ring-2 focus:ring-sky-500" />
              <button onClick={() => sendQuery()} disabled={loading || !query.trim()} className="rounded-full bg-sky-600 px-6 py-3 text-sm font-semibold text-white transition hover:bg-sky-700 disabled:opacity-60">
                Send
              </button>
            </div>
          </div>
          <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft h-fit">
            <p className="mb-4 font-semibold text-slate-900">Suggested questions</p>
            <div className="space-y-3">
              {suggestedQueries.map((q, i) => (
                <button key={i} onClick={() => sendQuery(q)} disabled={loading} className="w-full rounded-2xl bg-slate-50 px-4 py-3 text-left text-xs text-slate-700 transition hover:bg-sky-50 hover:text-sky-700 disabled:opacity-60">
                  {q}
                </button>
              ))}
            </div>
          </div>
        </div>
      </section>
    </main>
  );
}
