'use client';
import Link from 'next/link';
import { motion } from 'framer-motion';
import { SiteNav } from '@/components/site-nav';

const subjects = [
  { name: 'DBMS', units: ['Normalization', 'Transactions', 'Query Optimization'] },
  { name: 'Operating Systems', units: ['Process Scheduling', 'Memory Management', 'Deadlock'] },
  { name: 'Computer Networks', units: ['TCP IP Model', 'DNS', 'HTTP HTTPS'] },
  { name: 'DSA', units: ['Hashing', 'Trees', 'Graphs'] }
];

const toSlug = (value: string) => value.toLowerCase().trim().replace(/\s+/g, '-');

export default function LibraryPage() {
  return (
    <main>
      <SiteNav />
      <section className="mx-auto max-w-7xl px-5 py-20">
        <div className="mb-12 space-y-3">
          <p className="text-sm uppercase tracking-[0.3em] text-sky-600">Core subjects</p>
          <h1 className="text-4xl font-semibold text-slate-950">Subject Content Library</h1>
          <p className="max-w-2xl text-sm leading-7 text-slate-600">Complete unit-wise notes, definitions, formulas, and interview questions for DBMS, OS, Networks, and DSA.</p>
        </div>
        <div className="grid gap-6 md:grid-cols-2 lg:grid-cols-4">
          {subjects.map((subject) => (
            <motion.div key={subject.name} whileHover={{ y: -4 }} className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft transition">
              <h3 className="mb-4 text-lg font-semibold text-slate-950">{subject.name}</h3>
              <div className="space-y-2">
                {subject.units.map((unit) => (
                  <Link key={unit} href={`/library/${toSlug(subject.name)}/${toSlug(unit)}`} className="block rounded-2xl bg-slate-50 px-4 py-2 text-sm text-slate-700 transition hover:bg-sky-50 hover:text-sky-700">
                    {unit}
                  </Link>
                ))}
              </div>
            </motion.div>
          ))}
        </div>
      </section>
    </main>
  );
}
