import Link from 'next/link';
interface SectionCardProps {
  title: string;
  description: string;
  href: string;
  accent?: string;
}
export function SectionCard({ title, description, href, accent = 'from-sky-500 to-indigo-600' }: SectionCardProps) {
  return (
    <div className="group rounded-3xl border border-slate-200 bg-white p-6 shadow-soft transition">
      <div className={`mb-4 h-2 w-16 rounded-full bg-gradient-to-r ${accent}`} />
      <h3 className="text-xl font-semibold text-slate-900">{title}</h3>
      <p className="mt-3 text-sm leading-6 text-slate-600">{description}</p>
      <Link href={href} className="mt-6 inline-flex items-center gap-2 text-sm font-semibold text-sky-600 transition group-hover:text-sky-700">
        Explore <span aria-hidden="true">→</span>
      </Link>
    </div>
  );
}
