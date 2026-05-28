'use client';
import Link from 'next/link';
import { usePathname } from 'next/navigation';
import { useEffect, useState } from 'react';
const navItems = [
  { label: 'Home', href: '/' },
  { label: 'Practice', href: '/practice' },
  { label: 'DSA', href: '/dsa' },
  { label: 'Library', href: '/library' },
  { label: 'Interview', href: '/interview' },
  { label: 'Resume', href: '/resume' },
  { label: 'Jobs', href: '/jobs' },
  { label: 'Chat', href: '/chat' },
  { label: 'Database', href: '/database' }
];
export function SiteNav() {
  const pathname = usePathname();
  const [candidateName, setCandidateName] = useState('');

  useEffect(() => {
    const syncCandidate = () => {
      const token = localStorage.getItem('cc_token');
      const storedUser = localStorage.getItem('cc_user');
      if (!token || !storedUser) {
        setCandidateName('');
        return;
      }
      try {
        const parsed = JSON.parse(storedUser) as { name?: string };
        setCandidateName(parsed.name?.trim() || 'Candidate');
      } catch {
        setCandidateName('Candidate');
      }
    };

    syncCandidate();
    window.addEventListener('storage', syncCandidate);
    return () => window.removeEventListener('storage', syncCandidate);
  }, []);

  const logout = () => {
    localStorage.removeItem('cc_token');
    localStorage.removeItem('cc_user');
    setCandidateName('');
  };

  const firstName = candidateName.split(' ')[0] || 'Candidate';

  return (
    <nav className="sticky top-0 z-40 border-b border-slate-200 bg-white/95 backdrop-blur-lg shadow-sm">
      <div className="mx-auto flex max-w-7xl items-center justify-between gap-6 px-5 py-4">
        <Link href="/" className="flex items-center gap-3 text-slate-900">
          <div className="flex h-11 w-11 items-center justify-center rounded-2xl bg-gradient-to-br from-sky-500 to-indigo-600 text-white shadow-lg">CC</div>
          <div>
            <p className="text-lg font-semibold">CareerCraft</p>
            <p className="text-xs text-slate-500">Placement prep for the next generation</p>
          </div>
        </Link>
        <div className="hidden items-center gap-4 md:flex">
          {navItems.map((item) => (
            <Link
              key={item.href}
              href={item.href}
              className={`rounded-full px-4 py-2 text-sm font-medium transition ${pathname === item.href ? 'bg-slate-900 text-white shadow-sm' : 'text-slate-600 hover:text-slate-900 hover:bg-slate-100'}`}
            >
              {item.label}
            </Link>
          ))}
        </div>
        <div className="flex items-center gap-3">
          {candidateName ? (
            <>
              <Link href="/dashboard" title={candidateName} className="rounded-full bg-sky-600 px-4 py-2 text-sm font-semibold text-white shadow-lg transition hover:bg-sky-700">
                {firstName}
              </Link>
              <button onClick={logout} className="rounded-full border border-slate-200 bg-white px-4 py-2 text-sm font-semibold text-slate-700 transition hover:border-slate-300 hover:bg-slate-50">
                Log out
              </button>
            </>
          ) : (
            <>
              <Link href="/login" className="rounded-full border border-slate-200 bg-white px-4 py-2 text-sm font-semibold text-slate-700 transition hover:border-slate-300 hover:bg-slate-50">
                Log in
              </Link>
              <Link href="/register" className="rounded-full bg-sky-600 px-4 py-2 text-sm font-semibold text-white shadow-lg transition hover:bg-sky-700">
                Get started
              </Link>
            </>
          )}
        </div>
      </div>
    </nav>
  );
}
