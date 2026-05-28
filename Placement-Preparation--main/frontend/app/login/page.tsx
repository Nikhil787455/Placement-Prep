'use client';
import { useState } from 'react';
import Link from 'next/link';
import { SiteNav } from '@/components/site-nav';
export default function LoginPage() {
  const [email, setEmail] = useState('');
  const [password, setPassword] = useState('');
  const [error, setError] = useState('');
  const [loading, setLoading] = useState(false);
  const handleSubmit = async (event: React.FormEvent<HTMLFormElement>) => {
    event.preventDefault();
    setError('');
    setLoading(true);
    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
      const response = await fetch(`${apiUrl}/api/auth/login`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ email, password })
      });
      const data = await response.json();
      if (!response.ok) throw new Error(data.detail || 'Invalid credentials');
      localStorage.setItem('cc_token', data.access_token);
      localStorage.setItem('cc_user', JSON.stringify({
        id: data.user?.id,
        name: data.user?.name || email.split('@')[0] || 'Candidate',
        email: data.user?.email || email,
        role: data.user?.role
      }));
      window.location.href = '/dashboard';
    } catch (err) {
      setError((err as Error).message === 'Failed to fetch' ? 'Backend is not running. Start the backend on port 8000, then try again.' : (err as Error).message);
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
            <p className="text-sm uppercase tracking-[0.3em] text-sky-600">Welcome back</p>
            <h1 className="text-3xl font-semibold text-slate-950">Login to CareerCraft</h1>
            <p className="text-sm text-slate-500">Secure access to your dashboard, practice labs, interview coach, and resume intelligence.</p>
          </div>
          <form className="space-y-6" onSubmit={handleSubmit}>
            <div>
              <label className="mb-2 block text-sm font-medium text-slate-700">Email</label>
              <input value={email} onChange={(event) => setEmail(event.target.value)} required type="email" className="w-full rounded-3xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-900 outline-none transition focus:border-sky-500 focus:ring-2 focus:ring-sky-100" />
            </div>
            <div>
              <label className="mb-2 block text-sm font-medium text-slate-700">Password</label>
              <input value={password} onChange={(event) => setPassword(event.target.value)} required type="password" className="w-full rounded-3xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm text-slate-900 outline-none transition focus:border-sky-500 focus:ring-2 focus:ring-sky-100" />
            </div>
            {error ? <p className="rounded-3xl bg-rose-50 px-4 py-3 text-sm text-rose-700">{error}</p> : null}
            <div className="flex items-center justify-between gap-4">
              <button type="submit" disabled={loading} className="inline-flex min-w-[10rem] items-center justify-center rounded-full bg-sky-600 px-6 py-3 text-sm font-semibold text-white shadow-lg transition hover:bg-sky-700 disabled:cursor-not-allowed disabled:opacity-60">
                {loading ? 'Signing in…' : 'Sign in'}
              </button>
              <Link href="/forgot-password" className="text-sm font-medium text-slate-600 hover:text-slate-900">
                Forgot password?
              </Link>
            </div>
          </form>
          <p className="mt-8 text-center text-sm text-slate-500">
            New to CareerCraft?{' '}
            <Link href="/register" className="font-semibold text-slate-900 hover:text-sky-600">
              Create an account
            </Link>
          </p>
        </div>
      </section>
    </main>
  );
}
