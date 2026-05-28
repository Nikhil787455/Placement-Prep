export default function Loading() {
  return (
    <main className="min-h-screen bg-slate-50 px-5 py-16">
      <section className="mx-auto max-w-7xl">
        <div className="h-8 w-48 animate-pulse rounded-full bg-slate-200" />
        <div className="mt-10 grid gap-6 lg:grid-cols-3">
          <div className="h-64 animate-pulse rounded-3xl bg-white shadow-soft" />
          <div className="h-64 animate-pulse rounded-3xl bg-white shadow-soft lg:col-span-2" />
        </div>
      </section>
    </main>
  );
}
