import Link from 'next/link';
import { SectionCard } from '@/components/section-card';
import { SiteNav } from '@/components/site-nav';
const modules = [
  { title: 'Interactive Practice Studio', description: 'Write, run, and validate code for Python, Java, and C with a polished IDE experience.', href: '/practice' },
  { title: 'DSA Library', description: 'Explore practice questions by topic with detailed prompts, hints, and solutions.', href: '/dsa' },
  { title: 'Subject Content', description: 'Master DBMS, OS, Networks and DSA with unit-wise notes, MCQs, and revision guides.', href: '/library' },
  { title: 'AI Interview Agent', description: 'Simulate a role-based interview with feedback, scoring and next-step coaching.', href: '/interview' },
  { title: 'Resume Analyzer', description: 'Upload your resume and get strength, gaps, ATS tips and job readiness score.', href: '/resume' },
  { title: 'Job Search Assistant', description: 'Receive curated job matches, fit explanations, and skill improvement guidance.', href: '/jobs' }
];
export default function HomePage() {
  return (
    <main>
      <SiteNav />
      <section className="relative overflow-hidden">
        <div className="mx-auto max-w-7xl px-5 py-20 sm:py-24">
          <div className="grid gap-16 lg:grid-cols-2 lg:items-center">
            <div className="space-y-8">
              <div className="inline-flex rounded-full bg-sky-100 px-4 py-2 text-sm font-semibold text-sky-700">CareerCraft • Placement-ready platform</div>
              <div className="space-y-5">
                <h1 className="text-5xl font-semibold tracking-tight text-slate-950 sm:text-6xl">
                  Master placements with a premium preparation experience.
                </h1>
                <p className="max-w-2xl text-lg leading-8 text-slate-600">
                  CareerCraft brings interactive coding, subject mastery, AI interview coaching, resume intelligence, and job search automation into one elegant study hub.
                </p>
              </div>
              <div className="flex flex-col gap-4 sm:flex-row sm:items-center">
                <Link href="/register" className="inline-flex items-center justify-center rounded-full bg-sky-600 px-6 py-3 text-sm font-semibold text-white shadow-lg shadow-sky-200 transition hover:bg-sky-700">
                  Start free trial
                </Link>
                <Link href="/dashboard" className="inline-flex items-center justify-center rounded-full border border-slate-200 bg-white px-6 py-3 text-sm font-semibold text-slate-900 transition hover:bg-slate-50">
                  View dashboard
                </Link>
              </div>
              <div className="grid gap-4 sm:grid-cols-2">
                <div className="rounded-3xl bg-white p-6 shadow-soft">
                  <p className="text-sm uppercase tracking-[0.24em] text-slate-400">Weekly progress</p>
                  <p className="mt-3 text-3xl font-semibold text-slate-950">82%</p>
                  <p className="mt-2 text-sm leading-6 text-slate-600">Practice streak, interview readiness, and job-fit all improving together.</p>
                </div>
                <div className="rounded-3xl bg-white p-6 shadow-soft">
                  <p className="text-sm uppercase tracking-[0.24em] text-slate-400">AI coaching</p>
                  <p className="mt-3 text-3xl font-semibold text-slate-950">7 role paths</p>
                  <p className="mt-2 text-sm leading-6 text-slate-600">From SDE to ML and DevOps, the system adapts interview prompts and resume advice.</p>
                </div>
              </div>
            </div>
            <div className="relative">
              <div className="pointer-events-none absolute inset-0 rounded-[3rem] bg-gradient-to-br from-sky-200/70 via-white to-indigo-200 blur-3xl" />
              <div className="relative overflow-hidden rounded-[2.5rem] border border-slate-200 bg-white/80 p-8 shadow-soft">
                <div className="flex items-center justify-between">
                  <div>
                    <p className="text-sm font-semibold uppercase tracking-[0.3em] text-slate-500">Live studio</p>
                    <h2 className="mt-3 text-2xl font-semibold text-slate-950">Practice with code, feedback, and guided hints.</h2>
                  </div>
                  <div className="rounded-3xl bg-slate-900 px-4 py-2 text-xs font-semibold text-white">Python</div>
                </div>
                <div className="mt-8 space-y-4">
                  <div className="rounded-3xl bg-slate-950 p-5 text-sm text-slate-50">
                    <pre className="overflow-x-auto text-xs leading-6">{`def search(nums, target):
    lo, hi = 0, len(nums)-1
    while lo <= hi:
        mid = (lo + hi)//2
        if nums[mid] == target:
            return mid
        if nums[mid] < target:
            lo = mid + 1
        else:
            hi = mid - 1
    return -1
`}</pre>
                  </div>
                  <div className="grid gap-3 sm:grid-cols-3">
                    <div className="rounded-3xl bg-slate-900/95 p-4 text-white">
                      <p className="text-xs uppercase tracking-[0.24em] text-slate-400">Runtime</p>
                      <p className="mt-2 text-lg font-semibold">0.54s</p>
                    </div>
                    <div className="rounded-3xl bg-slate-900/95 p-4 text-white">
                      <p className="text-xs uppercase tracking-[0.24em] text-slate-400">Tests passed</p>
                      <p className="mt-2 text-lg font-semibold">12 / 12</p>
                    </div>
                    <div className="rounded-3xl bg-slate-900/95 p-4 text-white">
                      <p className="text-xs uppercase tracking-[0.24em] text-slate-400">Experience</p>
                      <p className="mt-2 text-lg font-semibold">Polished UI</p>
                    </div>
                  </div>
                </div>
              </div>
            </div>
          </div>
        </div>
      </section>
      <section className="mx-auto max-w-7xl px-5 py-24">
        <div className="grid gap-8 lg:grid-cols-3">
          {modules.map((module) => (
            <SectionCard key={module.href} title={module.title} description={module.description} href={module.href} />
          ))}
        </div>
      </section>
      <section className="mx-auto max-w-7xl px-5 py-24">
        <div className="grid gap-10 lg:grid-cols-2 lg:items-center">
          <div className="rounded-[2rem] bg-white p-10 shadow-soft">
            <div className="flex items-center gap-3 text-slate-500">
              <span className="inline-flex h-11 w-11 items-center justify-center rounded-2xl bg-sky-100 text-sky-700">01</span>
              <h2 className="text-3xl font-semibold text-slate-950">From practice to placement in one platform</h2>
            </div>
            <div className="mt-8 space-y-6 text-slate-600">
              <p>All learning modules share your profile and progressive score so practice sessions, mock interviews, and resume advice reflect your real strengths.</p>
              <p>Smart learning paths guide you through topics, track your performance, and surface the most impactful questions.</p>
              <p>Every page is built to feel modern, responsive, and designed for focus during preparation.</p>
            </div>
          </div>
          <div className="grid gap-6 sm:grid-cols-2">
            <div className="rounded-[2rem] bg-gradient-to-br from-sky-500 to-indigo-600 p-8 text-white shadow-soft">
              <p className="text-sm uppercase tracking-[0.24em] text-sky-100/80">Mock interview</p>
              <h3 className="mt-4 text-2xl font-semibold">Role-specific feedback</h3>
              <p className="mt-4 text-sm leading-6 text-sky-100/90">Practice full interviews with follow-up questions, transcript logs, and improvement advice.</p>
            </div>
            <div className="rounded-[2rem] bg-white p-8 shadow-soft">
              <p className="text-sm uppercase tracking-[0.24em] text-slate-400">Resume intelligence</p>
              <h3 className="mt-4 text-2xl font-semibold text-slate-950">ATS-ready insights</h3>
              <p className="mt-4 text-sm leading-6 text-slate-600">Upload your resume and get structured skills, gaps, and role alignment recommendations.</p>
            </div>
          </div>
        </div>
      </section>
    </main>
  );
}
