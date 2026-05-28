'use client';
import { useState } from 'react';
import Link from 'next/link';
import { SiteNav } from '@/components/site-nav';
export default function ForgotPasswordPage() {
  const [email, setEmail] = useState('');
  const [message, setMessage] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const handleSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setError('');
    setMessage('');
    setLoading(true);
    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
      const response = await fetch(`${apiUrl}/api/auth/forgot-password`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email })
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || 'Unable to send reset link');
      setMessage('We sent a reset link to your email.');
    } catch (err) {
      setError((err as Error).message);
    } finally {
      setLoading(false);
    }
  };
  return (
    <main>
      <SiteNav />
      <section className="mx-auto max-w-3xl px-5 py-20">
        <div className="rounded-[2rem] border border-slate-200 bg-white p-10 shadow-soft">
          <div className="mb-8 space-y-3 text-center">
            <p className="text-sm uppercase tracking-[0.3em] text-slate-500">Password help</p>
            <h1 className="text-3xl font-semibold text-slate-950">Recover your account</h1>
            <p className="text-sm text-slate-500">Enter the email associated with your CareerCraft account and we’ll send recovery instructions.</p>
          </div>
          <form className="space-y-6" onSubmit={handleSubmit}>
            <div>
              <label className="mb-2 block text-sm font-medium text-slate-700">Email</label>
              <input value={email} onChange={(event) => setEmail(event.target.value)} required type="email" className="w-full rounded-3xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-900 outline-none transition focus:border-sky-500 focus:ring-2 focus:ring-sky-100" />
            </div>
            {error ? <p className="rounded-3xl bg-rose-50 px-4 py-3 text-sm text-rose-700">{error}</p> : null}
            {message ? <p className="rounded-3xl bg-emerald-50 px-4 py-3 text-sm text-emerald-700">{message}</p> : null}
            <button type="submit" disabled={loading} className="inline-flex min-w-[10rem] items-center justify-center rounded-full bg-slate-900 px-6 py-3 text-sm font-semibold text-white shadow-lg transition hover:bg-slate-700 disabled:cursor-not-allowed disabled:opacity-60">
              {loading ? 'Sending…' : 'Send reset email'}
            </button>
          </form>
          <p className="mt-8 text-center text-sm text-slate-500">
            Remembered your password?{' '}
            <Link href="/login" className="font-semibold text-slate-900 hover:text-sky-600">
              Return to login
            </Link>
          </p>
        </div>
      </section>
    </main>
  );
}
