import { SiteNav } from '@/components/site-nav';
import Link from 'next/link';
const stats = [
  { label: 'Practice sessions', value: '28', description: 'Carefully tracked coding sessions this month.' },
  { label: 'Interview mocks', value: '6', description: 'Role-based interview rounds completed.' },
  { label: 'Resume score', value: '88/100', description: 'ATS readiness and skill match score.' }
];
const quickActions = [
  { title: 'Continue practice', href: '/practice' },
  { title: 'Review DSA streak', href: '/dsa' },
  { title: 'Start mock interview', href: '/interview' },
  { title: 'Analyze resume', href: '/resume' },
  { title: 'View database history', href: '/database' }
];
export default function DashboardPage() {
  return (
    <main>
      <SiteNav />
      <section className="mx-auto max-w-7xl px-5 py-20">
        <div className="grid gap-8 lg:grid-cols-[1.2fr_0.8fr]">
          <div className="space-y-8">
            <div className="rounded-[2rem] border border-slate-200 bg-white p-10 shadow-soft">
              <div className="flex flex-wrap items-center justify-between gap-6">
                <div>
                  <p className="text-sm uppercase tracking-[0.3em] text-slate-400">Dashboard</p>
                  <h1 className="mt-4 text-4xl font-semibold text-slate-950">Welcome back, learner</h1>
                  <p className="mt-4 max-w-2xl text-sm leading-7 text-slate-600">Your latest performance, progress, and suggested next steps are ready to continue.</p>
                </div>
                <div className="rounded-3xl bg-sky-50 px-5 py-4 text-sky-700 shadow-sm">
                  <p className="text-sm uppercase tracking-[0.3em]">Current focus</p>
                  <p className="mt-2 text-xl font-semibold">DSA + Interview prep</p>
                </div>
              </div>
            </div>
            <div className="grid gap-6 sm:grid-cols-3">
              {stats.map((stat) => (
                <div key={stat.label} className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
                  <p className="text-sm font-semibold uppercase tracking-[0.24em] text-slate-400">{stat.label}</p>
                  <p className="mt-4 text-4xl font-semibold text-slate-950">{stat.value}</p>
                  <p className="mt-3 text-sm leading-6 text-slate-600">{stat.description}</p>
                </div>
              ))}
            </div>
            <div className="rounded-[2rem] border border-slate-200 bg-white p-8 shadow-soft">
              <div className="flex flex-wrap items-center justify-between gap-4">
                <div>
                  <p className="text-sm uppercase tracking-[0.3em] text-slate-400">Focused learning</p>
                  <h2 className="mt-3 text-2xl font-semibold text-slate-950">Today’s path</h2>
                </div>
                <Link href="/library" className="rounded-full border border-slate-200 bg-slate-50 px-5 py-3 text-sm font-semibold text-slate-700 hover:bg-slate-100">
                  Open subject library
                </Link>
              </div>
              <div className="mt-8 grid gap-4 md:grid-cols-3">
                <div className="rounded-3xl bg-slate-50 p-6">
                  <h3 className="font-semibold text-slate-950">DSA: Trees</h3>
                  <p className="mt-3 text-sm text-slate-600">Finish 3 medium questions and review the video explanation for tree traversals.</p>
                </div>
                <div className="rounded-3xl bg-slate-50 p-6">
                  <h3 className="font-semibold text-slate-950">OS: Scheduling</h3>
                  <p className="mt-3 text-sm text-slate-600">Read the O(1) notes on CPU scheduling and answer 5 practice MCQs.</p>
                </div>
                <div className="rounded-3xl bg-slate-50 p-6">
                  <h3 className="font-semibold text-slate-950">Interview: SDE</h3>
                  <p className="mt-3 text-sm text-slate-600">Launch a role-based mock interview and capture feedback from the AI agent.</p>
                </div>
              </div>
            </div>
          </div>
          <aside className="space-y-6">
            <div className="rounded-[2rem] border border-slate-200 bg-white p-8 shadow-soft">
              <p className="text-sm uppercase tracking-[0.3em] text-slate-400">Quick actions</p>
              <div className="mt-6 grid gap-4">
                {quickActions.map((action) => (
                  <Link key={action.href} href={action.href} className="rounded-3xl border border-slate-200 bg-slate-50 px-5 py-4 text-sm font-semibold text-slate-900 transition hover:border-slate-300 hover:bg-white">
                    {action.title}
                  </Link>
                ))}
              </div>
            </div>
            <div className="rounded-[2rem] border border-slate-200 bg-white p-8 shadow-soft">
              <p className="text-sm uppercase tracking-[0.3em] text-slate-400">Monthly milestone</p>
              <div className="mt-6 space-y-4">
                <div className="rounded-3xl bg-sky-50 p-5">
                  <p className="text-sm font-semibold text-sky-700">Skyrocket your confidence</p>
                  <p className="mt-2 text-sm text-slate-600">Complete three mock interviews and one resume review by the end of the month.</p>
                </div>
                <div className="rounded-3xl bg-slate-50 p-5">
                  <p className="text-sm font-semibold text-slate-900">Top recommendation</p>
                  <p className="mt-2 text-sm text-slate-600">Prioritize algorithm patterns in arrays, graphs, and DP for interview readiness.</p>
                </div>
              </div>
            </div>
          </aside>
        </div>
      </section>
    </main>
  );
}
