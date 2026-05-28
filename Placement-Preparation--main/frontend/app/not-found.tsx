import Link from 'next/link';
import { SiteNav } from '@/components/site-nav';

export default function NotFound() {
  return (
    <main>
      <SiteNav />
      <section className="mx-auto flex min-h-[70vh] max-w-3xl flex-col justify-center px-5 py-16">
        <div className="space-y-6 rounded-3xl border border-slate-200 bg-white p-8 shadow-soft">
          <p className="text-sm font-semibold uppercase tracking-[0.3em] text-sky-600">Page not found</p>
          <div className="space-y-3">
            <h1 className="text-3xl font-semibold text-slate-950">This page is not available.</h1>
            <p className="text-sm leading-7 text-slate-600">Use the dashboard or DSA library to continue your placement prep.</p>
          </div>
          <div className="flex flex-col gap-3 sm:flex-row">
            <Link href="/dashboard" className="rounded-full bg-sky-600 px-5 py-3 text-center text-sm font-semibold text-white transition hover:bg-sky-700">
              Open dashboard
            </Link>
            <Link href="/dsa" className="rounded-full border border-slate-200 bg-white px-5 py-3 text-center text-sm font-semibold text-slate-900 transition hover:bg-slate-50">
              View DSA
            </Link>
          </div>
        </div>
      </section>
    </main>
  );
}
