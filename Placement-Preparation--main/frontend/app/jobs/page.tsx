'use client';
import Link from 'next/link';
import { SiteNav } from '@/components/site-nav';

export default function JobsPage() {
  const jobs = [
    { title: 'Software Development Engineer I', company: 'Nimbus Labs', location: 'Bengaluru, India', experience: '0-2 years', role: 'SDE', matchScore: 85 },
    { title: 'Frontend Developer', company: 'Aurora Tech', location: 'Remote', experience: '1-3 years', role: 'Frontend Developer', matchScore: 72 },
    { title: 'DevOps Engineer', company: 'CloudWave', location: 'Hyderabad, India', experience: '2-4 years', role: 'DevOps Engineer', matchScore: 60 }
  ];

  return (
    <main>
      <SiteNav />
      <section className="mx-auto max-w-7xl px-5 py-20">
        <div className="mb-12 space-y-3">
          <p className="text-sm uppercase tracking-[0.3em] text-sky-600">Your perfect fit</p>
          <h1 className="text-4xl font-semibold text-slate-950">Job Recommendations</h1>
          <p className="max-w-2xl text-sm leading-7 text-slate-600">Curated job matches tailored to your resume, skills, and role preferences. See why each role fits your profile.</p>
        </div>
        <div className="space-y-4">
          {jobs.map((job, i) => (
            <div key={i} className="rounded-3xl border border-slate-200 bg-white p-8 shadow-soft">
              <div className="flex flex-wrap items-start justify-between gap-6">
                <div className="flex-1">
                  <h3 className="text-xl font-semibold text-slate-950">{job.title}</h3>
                  <p className="mt-2 text-sm text-slate-600">{job.company} • {job.location}</p>
                  <p className="mt-1 text-xs text-slate-500">Experience: {job.experience}</p>
                </div>
                <div className="rounded-full bg-green-100 px-4 py-2 text-center">
                  <p className="text-sm font-semibold text-green-700">{job.matchScore}%</p>
                  <p className="text-xs text-green-600">match</p>
                </div>
              </div>
              <div className="mt-6 grid gap-4 sm:grid-cols-2">
                <div>
                  <p className="text-sm font-semibold text-slate-900">Why this fits</p>
                  <p className="mt-2 text-xs text-slate-600">Matches your {job.role} skills and career goals. Strong alignment with your resume keywords.</p>
                </div>
                <div>
                  <p className="text-sm font-semibold text-slate-900">To improve fit</p>
                  <p className="mt-2 text-xs text-slate-600">Add more specific project examples and quantify your impact in key technical areas.</p>
                </div>
              </div>
              <Link href="#" className="mt-6 inline-flex items-center gap-2 text-sm font-semibold text-sky-600 hover:text-sky-700">
                View job details <span aria-hidden="true">→</span>
              </Link>
            </div>
          ))}
        </div>
      </section>
    </main>
  );
}
