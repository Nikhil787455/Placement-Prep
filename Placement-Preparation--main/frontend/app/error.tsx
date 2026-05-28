'use client';

import Link from 'next/link';

export default function GlobalError({ error, reset }: { error: Error & { digest?: string }; reset: () => void }) {
  return (
    <main className="min-h-screen bg-slate-50 px-5 py-16 text-slate-900">
      <section className="mx-auto flex min-h-[70vh] max-w-3xl flex-col justify-center">
        <div className="space-y-6 rounded-3xl border border-slate-200 bg-white p-8 shadow-soft">
          <p className="text-sm font-semibold uppercase tracking-[0.3em] text-red-500">Something went wrong</p>
          <div className="space-y-3">
            <h1 className="text-3xl font-semibold text-slate-950">CareerCraft needs a quick refresh.</h1>
            <p className="text-sm leading-7 text-slate-600">
              The page hit a temporary rendering error. Try again, or go back to the dashboard while the dev server refreshes.
            </p>
            {error?.message && <p className="rounded-2xl bg-slate-50 p-4 text-xs text-slate-500">{error.message}</p>}
          </div>
          <div className="flex flex-col gap-3 sm:flex-row">
            <button onClick={reset} className="rounded-full bg-sky-600 px-5 py-3 text-sm font-semibold text-white transition hover:bg-sky-700">
              Try again
            </button>
            <Link href="/dashboard" className="rounded-full border border-slate-200 bg-white px-5 py-3 text-center text-sm font-semibold text-slate-900 transition hover:bg-slate-50">
              Open dashboard
            </Link>
          </div>
        </div>
      </section>
    </main>
  );
}
