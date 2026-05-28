'use client';

import { useEffect, useMemo, useState } from 'react';
import Link from 'next/link';
import { SiteNav } from '@/components/site-nav';

type LabMode = 'sql' | 'dsa' | 'os' | 'cn';
type Language = 'python' | 'java' | 'c';
type Algorithm = 'fcfs' | 'sjf' | 'priority' | 'rr';
type SqlCell = string | number | null;

interface SQLChallenge {
  id: string;
  title: string;
  difficulty: string;
  concept: string;
  tables: string[];
  prompt: string;
  starter_query: string;
  expected_columns: string[];
  schema: string;
}

interface SQLRunResult {
  correct: boolean;
  message: string;
  columns: string[];
  rows: SqlCell[][];
  expected_columns: string[];
  expected_rows: SqlCell[][];
  error?: string;
}

interface ProcessItem {
  pid: string;
  arrival: number;
  burst: number;
  priority: number;
}

interface ScheduleSegment {
  pid: string;
  start: number;
  end: number;
}

interface ScheduleMetric {
  pid: string;
  completion: number;
  turnaround: number;
  waiting: number;
}

interface ScheduleResult {
  segments: ScheduleSegment[];
  metrics: ScheduleMetric[];
  averageWaiting: number;
  averageTurnaround: number;
  error?: string;
}

interface SubnetResult {
  ip: string;
  cidr: number;
  mask: string;
  wildcard: string;
  network: string;
  broadcast: string;
  firstHost: string;
  lastHost: string;
  usableHosts: number;
  binaryNetwork: string;
  error?: string;
}

const labModes: Array<{ id: LabMode; label: string; eyebrow: string }> = [
  { id: 'sql', label: 'SQL Lab', eyebrow: 'DBMS' },
  { id: 'dsa', label: 'Code Runner', eyebrow: 'DSA' },
  { id: 'os', label: 'Scheduler', eyebrow: 'OS' },
  { id: 'cn', label: 'Network Lab', eyebrow: 'CN' }
];

const snippets: Record<Language, string> = {
  python: `nums = [2, 7, 11, 15]
target = 9

seen = {}
for i, num in enumerate(nums):
    need = target - num
    if need in seen:
        print([seen[need], i])
        break
    seen[num] = i
`,
  java: `import java.util.*;

class Solution {
    public static void main(String[] args) {
        int[] nums = {2, 7, 11, 15};
        int target = 9;
        Map<Integer, Integer> seen = new HashMap<>();

        for (int i = 0; i < nums.length; i++) {
            int need = target - nums[i];
            if (seen.containsKey(need)) {
                System.out.println("[" + seen.get(need) + ", " + i + "]");
                return;
            }
            seen.put(nums[i], i);
        }
    }
}
`,
  c: `#include <stdio.h>

int main() {
    int nums[] = {2, 7, 11, 15};
    int target = 9;
    int n = 4;

    for (int i = 0; i < n; i++) {
        for (int j = i + 1; j < n; j++) {
            if (nums[i] + nums[j] == target) {
                printf("[%d, %d]\\n", i, j);
                return 0;
            }
        }
    }
    return 0;
}
`
};

const defaultProcessInput = `P1,0,6,2
P2,1,4,1
P3,2,7,3
P4,4,3,2`;

const scheduleLabels: Record<Algorithm, string> = {
  fcfs: 'FCFS',
  sjf: 'SJF',
  priority: 'Priority',
  rr: 'Round Robin'
};

const methods = ['GET', 'POST', 'PUT', 'DELETE'];

export default function PracticePage() {
  const [activeLab, setActiveLab] = useState<LabMode>('sql');
  const [sqlChallenges, setSqlChallenges] = useState<SQLChallenge[]>([]);
  const [selectedSqlId, setSelectedSqlId] = useState('');
  const [sqlQuery, setSqlQuery] = useState('');
  const [sqlResult, setSqlResult] = useState<SQLRunResult | null>(null);
  const [sqlLoading, setSqlLoading] = useState(false);
  const [sqlError, setSqlError] = useState('');

  const [language, setLanguage] = useState<Language>('python');
  const [code, setCode] = useState(snippets.python);
  const [stdin, setStdin] = useState('');
  const [output, setOutput] = useState('');
  const [running, setRunning] = useState(false);

  const [algorithm, setAlgorithm] = useState<Algorithm>('fcfs');
  const [processInput, setProcessInput] = useState(defaultProcessInput);
  const [quantum, setQuantum] = useState(2);

  const [cidrInput, setCidrInput] = useState('192.168.10.34/27');
  const [httpMethod, setHttpMethod] = useState('GET');
  const [httpHost, setHttpHost] = useState('api.careercraft.local');
  const [httpPath, setHttpPath] = useState('/api/dsa');
  const [httpBody, setHttpBody] = useState('');

  useEffect(() => {
    const loadSqlChallenges = async () => {
      setSqlError('');
      try {
        const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
        const response = await fetch(`${apiUrl}/api/labs/sql`);
        if (!response.ok) {
          throw new Error('SQL lab could not be loaded');
        }
        const data = await response.json();
        const challenges = Array.isArray(data) ? data : [];
        setSqlChallenges(challenges);
        if (challenges.length > 0) {
          setSelectedSqlId(challenges[0].id);
          setSqlQuery(challenges[0].starter_query);
        }
      } catch (err) {
        console.error('Failed to load SQL challenges:', err);
        setSqlError('Start the backend on port 8000 to load SQL challenges.');
      }
    };
    loadSqlChallenges();
  }, []);

  const selectedSql = useMemo(
    () => sqlChallenges.find((challenge) => challenge.id === selectedSqlId) || sqlChallenges[0],
    [selectedSqlId, sqlChallenges]
  );

  const schedule = useMemo(() => buildSchedule(processInput, algorithm, quantum), [processInput, algorithm, quantum]);
  const subnet = useMemo(() => calculateSubnet(cidrInput), [cidrInput]);
  const httpPreview = useMemo(() => {
    const cleanPath = httpPath.startsWith('/') ? httpPath : `/${httpPath}`;
    const body = httpBody.trim();
    const headers = [`${httpMethod} ${cleanPath} HTTP/1.1`, `Host: ${httpHost}`, 'Connection: close'];
    if (body) {
      headers.push('Content-Type: application/json', `Content-Length: ${body.length}`);
    }
    return `${headers.join('\n')}\n\n${body}`;
  }, [httpBody, httpHost, httpMethod, httpPath]);

  const selectSqlChallenge = (challenge: SQLChallenge) => {
    setSelectedSqlId(challenge.id);
    setSqlQuery(challenge.starter_query);
    setSqlResult(null);
  };

  const runSql = async () => {
    if (!selectedSql) return;
    setSqlLoading(true);
    setSqlResult(null);
    setSqlError('');
    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
      const response = await fetch(`${apiUrl}/api/labs/sql/run`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ challenge_id: selectedSql.id, query: sqlQuery })
      });
      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.detail || 'SQL execution failed');
      }
      setSqlResult(data);
    } catch (err) {
      setSqlError(err instanceof Error ? err.message : 'Unable to run SQL query.');
    } finally {
      setSqlLoading(false);
    }
  };

  const changeLanguage = (next: Language) => {
    setLanguage(next);
    setCode(snippets[next]);
    setOutput('');
  };

  const runCode = async () => {
    setRunning(true);
    setOutput('');
    try {
      const apiUrl = process.env.NEXT_PUBLIC_API_URL || 'http://localhost:8000';
      const response = await fetch(`${apiUrl}/api/code/run`, {
        method: 'POST',
        headers: { 'Content-Type': 'application/json' },
        body: JSON.stringify({ language, code, stdin })
      });
      const data = await response.json();
      if (!response.ok) {
        throw new Error(data.detail || 'Code execution failed');
      }
      setOutput(data.stdout || data.stderr || 'Program finished with no output.');
    } catch (err) {
      setOutput(err instanceof Error ? err.message : 'Unable to run code. Make sure the backend is running.');
    } finally {
      setRunning(false);
    }
  };

  return (
    <main>
      <SiteNav />
      <section className="mx-auto max-w-7xl px-5 py-16">
        <div className="mb-8 space-y-3">
          <p className="text-sm uppercase tracking-[0.3em] text-sky-600">Subject practice environments</p>
          <h1 className="text-4xl font-semibold text-slate-950">Interactive Practice Labs</h1>
          <p className="max-w-2xl text-sm leading-7 text-slate-600">
            Solve SQL questions, run DSA code, simulate OS scheduling, and calculate network fundamentals in one workspace.
          </p>
        </div>

        <div className="mb-8 grid gap-3 sm:grid-cols-2 lg:grid-cols-4">
          {labModes.map((lab) => (
            <button
              key={lab.id}
              onClick={() => setActiveLab(lab.id)}
              className={`rounded-3xl border p-5 text-left transition ${
                activeLab === lab.id ? 'border-slate-900 bg-slate-950 text-white shadow-soft' : 'border-slate-200 bg-white text-slate-900 hover:border-slate-300'
              }`}
            >
              <span className={`text-xs font-semibold uppercase tracking-[0.24em] ${activeLab === lab.id ? 'text-sky-200' : 'text-sky-600'}`}>{lab.eyebrow}</span>
              <span className="mt-2 block text-lg font-semibold">{lab.label}</span>
            </button>
          ))}
        </div>

        {activeLab === 'sql' && (
          <div className="grid gap-8 lg:grid-cols-[340px_minmax(0,1fr)]">
            <aside className="space-y-5 lg:sticky lg:top-24 lg:h-fit">
              <div className="rounded-3xl border border-slate-200 bg-white p-5 shadow-soft">
                <div className="mb-4 flex items-center justify-between gap-3">
                  <p className="text-sm font-semibold uppercase tracking-[0.24em] text-slate-400">Questions</p>
                  <span className="rounded-full bg-sky-50 px-3 py-1 text-xs font-semibold text-sky-700">{sqlChallenges.length || 12}</span>
                </div>
                <div className="space-y-2">
                  {sqlChallenges.map((challenge, index) => (
                    <button
                      key={challenge.id}
                      onClick={() => selectSqlChallenge(challenge)}
                      className={`w-full rounded-2xl border px-4 py-3 text-left text-sm transition ${
                        selectedSql?.id === challenge.id ? 'border-sky-200 bg-sky-50 text-sky-900' : 'border-transparent bg-slate-50 text-slate-700 hover:bg-slate-100'
                      }`}
                    >
                      <span className="block font-semibold">{index + 1}. {challenge.title}</span>
                      <span className="mt-1 block text-xs text-slate-500">{challenge.concept}</span>
                    </button>
                  ))}
                  {sqlError && sqlChallenges.length === 0 ? <p className="rounded-2xl bg-rose-50 p-4 text-sm text-rose-700">{sqlError}</p> : null}
                </div>
              </div>
            </aside>

            <div className="space-y-6">
              {selectedSql ? (
                <>
                  <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
                    <div className="flex flex-wrap items-start justify-between gap-4">
                      <div>
                        <p className="text-sm font-semibold uppercase tracking-[0.24em] text-slate-400">{selectedSql.concept}</p>
                        <h2 className="mt-2 text-2xl font-semibold text-slate-950">{selectedSql.title}</h2>
                      </div>
                      <span className={`rounded-full px-3 py-1 text-xs font-semibold ${difficultyClass(selectedSql.difficulty)}`}>{selectedSql.difficulty}</span>
                    </div>
                    <p className="mt-5 text-sm leading-7 text-slate-700">{selectedSql.prompt}</p>
                    <div className="mt-5 flex flex-wrap gap-2">
                      {selectedSql.tables.map((table) => (
                        <span key={table} className="rounded-full bg-slate-100 px-3 py-1 text-xs font-semibold text-slate-600">{table}</span>
                      ))}
                    </div>
                  </div>

                  <div className="grid gap-6 xl:grid-cols-[minmax(0,1fr)_330px]">
                    <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
                      <div className="mb-4 flex flex-wrap items-center justify-between gap-3">
                        <p className="text-sm font-semibold uppercase tracking-[0.24em] text-slate-400">SQL Editor</p>
                        <div className="flex gap-3">
                          <button onClick={() => setSqlQuery(selectedSql.starter_query)} className="rounded-full border border-slate-200 bg-white px-4 py-2 text-sm font-semibold text-slate-700 hover:bg-slate-50">
                            Reset
                          </button>
                          <button onClick={runSql} disabled={sqlLoading} className="rounded-full bg-sky-600 px-5 py-2 text-sm font-semibold text-white shadow-lg transition hover:bg-sky-700 disabled:opacity-60">
                            {sqlLoading ? 'Running...' : 'Run SQL'}
                          </button>
                        </div>
                      </div>
                      <textarea
                        value={sqlQuery}
                        onChange={(event) => setSqlQuery(event.target.value)}
                        spellCheck={false}
                        className="h-[320px] w-full resize-y rounded-2xl border border-slate-800 bg-slate-950 p-4 font-mono text-sm leading-6 text-slate-50 outline-none focus:ring-2 focus:ring-sky-500"
                      />
                      {sqlError && sqlChallenges.length > 0 ? <p className="mt-4 rounded-2xl bg-rose-50 p-4 text-sm text-rose-700">{sqlError}</p> : null}
                    </div>

                    <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
                      <p className="mb-4 text-sm font-semibold uppercase tracking-[0.24em] text-slate-400">Schema</p>
                      <pre className="max-h-[420px] overflow-auto whitespace-pre-wrap rounded-2xl bg-slate-950 p-4 font-mono text-xs leading-5 text-slate-50">{selectedSql.schema}</pre>
                    </div>
                  </div>

                  {sqlResult ? (
                    <div className="grid gap-6 xl:grid-cols-2">
                      <div className={`rounded-3xl border p-6 shadow-soft ${sqlResult.correct ? 'border-green-200 bg-green-50' : 'border-amber-200 bg-amber-50'}`}>
                        <p className={`text-sm font-semibold ${sqlResult.correct ? 'text-green-700' : 'text-amber-700'}`}>{sqlResult.message}</p>
                        {sqlResult.error ? <p className="mt-3 text-sm text-rose-700">{sqlResult.error}</p> : null}
                        <ResultTable columns={sqlResult.columns} rows={sqlResult.rows} title="Your Output" />
                      </div>
                      <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
                        <p className="text-sm font-semibold text-slate-700">Expected Output</p>
                        <ResultTable columns={sqlResult.expected_columns} rows={sqlResult.expected_rows} title="Expected Output" />
                      </div>
                    </div>
                  ) : null}
                </>
              ) : (
                <div className="rounded-3xl border border-slate-200 bg-white p-8 text-sm text-slate-600 shadow-soft">Loading SQL lab...</div>
              )}
            </div>
          </div>
        )}

        {activeLab === 'dsa' && (
          <div className="grid gap-8 lg:grid-cols-[minmax(0,1fr)_360px]">
            <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
              <div className="mb-5 flex flex-wrap items-center justify-between gap-3">
                <div>
                  <p className="text-sm font-semibold uppercase tracking-[0.24em] text-slate-400">Practice Studio</p>
                  <h2 className="mt-2 text-2xl font-semibold text-slate-950">Run Code</h2>
                </div>
                <div className="flex rounded-full bg-slate-100 p-1">
                  {(['python', 'java', 'c'] as Language[]).map((item) => (
                    <button
                      key={item}
                      onClick={() => changeLanguage(item)}
                      className={`rounded-full px-4 py-2 text-sm font-semibold capitalize transition ${language === item ? 'bg-sky-600 text-white shadow-sm' : 'text-slate-600 hover:text-slate-950'}`}
                    >
                      {item}
                    </button>
                  ))}
                </div>
              </div>

              <textarea
                value={code}
                onChange={(event) => setCode(event.target.value)}
                spellCheck={false}
                className="h-[420px] w-full resize-y rounded-2xl border border-slate-800 bg-slate-950 p-4 font-mono text-sm leading-6 text-slate-50 outline-none focus:ring-2 focus:ring-sky-500"
              />

              <div className="mt-5 grid gap-4 md:grid-cols-[1fr_auto]">
                <textarea
                  value={stdin}
                  onChange={(event) => setStdin(event.target.value)}
                  placeholder="Optional input"
                  className="min-h-24 rounded-2xl border border-slate-200 bg-slate-50 p-4 font-mono text-sm text-slate-900 outline-none focus:ring-2 focus:ring-sky-500"
                />
                <div className="flex flex-col gap-3">
                  <button onClick={runCode} disabled={running} className="rounded-full bg-sky-600 px-7 py-3 text-sm font-semibold text-white shadow-lg transition hover:bg-sky-700 disabled:opacity-60">
                    {running ? 'Running...' : 'Run code'}
                  </button>
                  <button onClick={() => setCode(snippets[language])} className="rounded-full border border-slate-200 bg-white px-7 py-3 text-sm font-semibold text-slate-900 transition hover:bg-slate-50">
                    Reset sample
                  </button>
                </div>
              </div>

              <div className="mt-5 rounded-2xl bg-slate-950 p-4">
                <p className="mb-3 text-xs font-semibold uppercase tracking-[0.24em] text-slate-400">Output</p>
                <pre className="min-h-24 whitespace-pre-wrap font-mono text-sm leading-6 text-slate-50">{output || 'Output will appear here after running your code.'}</pre>
              </div>
            </div>

            <aside className="space-y-6">
              <Link href="/dsa" className="block rounded-3xl border border-slate-200 bg-white p-6 shadow-soft transition hover:shadow-md">
                <p className="text-sm font-semibold uppercase tracking-[0.24em] text-sky-600">Question bank</p>
                <h3 className="mt-3 text-lg font-semibold text-slate-950">Open DSA problems</h3>
                <p className="mt-3 text-sm leading-6 text-slate-600">Pick a topic question and use the editor on the problem page for focused solving.</p>
              </Link>
              <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
                <p className="text-sm font-semibold uppercase tracking-[0.24em] text-slate-400">Sample focus</p>
                <ul className="mt-4 space-y-3 text-sm text-slate-700">
                  <li>Arrays and hashing</li>
                  <li>Stacks and queues</li>
                  <li>Trees, graphs, and DP</li>
                </ul>
              </div>
            </aside>
          </div>
        )}

        {activeLab === 'os' && (
          <div className="grid gap-8 lg:grid-cols-[minmax(0,1fr)_380px]">
            <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
              <div className="mb-5 flex flex-wrap items-center justify-between gap-4">
                <div>
                  <p className="text-sm font-semibold uppercase tracking-[0.24em] text-slate-400">CPU scheduling</p>
                  <h2 className="mt-2 text-2xl font-semibold text-slate-950">Process Scheduler Lab</h2>
                </div>
                <div className="flex flex-wrap rounded-full bg-slate-100 p-1">
                  {(['fcfs', 'sjf', 'priority', 'rr'] as Algorithm[]).map((item) => (
                    <button
                      key={item}
                      onClick={() => setAlgorithm(item)}
                      className={`rounded-full px-4 py-2 text-sm font-semibold transition ${algorithm === item ? 'bg-sky-600 text-white shadow-sm' : 'text-slate-600 hover:text-slate-950'}`}
                    >
                      {scheduleLabels[item]}
                    </button>
                  ))}
                </div>
              </div>
              <textarea
                value={processInput}
                onChange={(event) => setProcessInput(event.target.value)}
                spellCheck={false}
                className="h-52 w-full resize-y rounded-2xl border border-slate-200 bg-slate-50 p-4 font-mono text-sm leading-6 text-slate-900 outline-none focus:ring-2 focus:ring-sky-500"
              />
              {algorithm === 'rr' ? (
                <label className="mt-4 flex max-w-xs items-center gap-3 text-sm font-semibold text-slate-700">
                  Time quantum
                  <input
                    type="number"
                    min={1}
                    value={quantum}
                    onChange={(event) => setQuantum(Math.max(1, Number(event.target.value) || 1))}
                    className="w-24 rounded-2xl border border-slate-200 bg-white px-3 py-2 text-sm outline-none focus:ring-2 focus:ring-sky-500"
                  />
                </label>
              ) : null}

              {schedule.error ? (
                <p className="mt-5 rounded-2xl bg-rose-50 p-4 text-sm text-rose-700">{schedule.error}</p>
              ) : (
                <div className="mt-6 space-y-6">
                  <div>
                    <p className="mb-3 text-sm font-semibold uppercase tracking-[0.24em] text-slate-400">Gantt Chart</p>
                    <div className="flex min-h-20 overflow-hidden rounded-2xl border border-slate-200 bg-slate-100">
                      {schedule.segments.map((segment, index) => (
                        <div
                          key={`${segment.pid}-${segment.start}-${segment.end}-${index}`}
                          className={`flex min-w-[4.5rem] flex-col items-center justify-center px-3 py-4 text-xs font-semibold ${segment.pid === 'Idle' ? 'bg-slate-200 text-slate-600' : segmentClass(index)}`}
                          style={{ flexGrow: Math.max(1, segment.end - segment.start), flexBasis: 0 }}
                        >
                          <span>{segment.pid}</span>
                          <span className="mt-1 opacity-80">{segment.start}-{segment.end}</span>
                        </div>
                      ))}
                    </div>
                  </div>
                  <div className="grid gap-4 sm:grid-cols-2">
                    <div className="rounded-2xl bg-sky-50 p-5">
                      <p className="text-sm text-slate-600">Average waiting time</p>
                      <p className="mt-2 text-3xl font-semibold text-slate-950">{schedule.averageWaiting.toFixed(2)}</p>
                    </div>
                    <div className="rounded-2xl bg-emerald-50 p-5">
                      <p className="text-sm text-slate-600">Average turnaround time</p>
                      <p className="mt-2 text-3xl font-semibold text-slate-950">{schedule.averageTurnaround.toFixed(2)}</p>
                    </div>
                  </div>
                  <div className="overflow-hidden rounded-2xl border border-slate-200">
                    <table className="w-full text-left text-sm">
                      <thead className="bg-slate-50 text-xs uppercase tracking-[0.16em] text-slate-500">
                        <tr>
                          <th className="px-4 py-3">PID</th>
                          <th className="px-4 py-3">Completion</th>
                          <th className="px-4 py-3">Turnaround</th>
                          <th className="px-4 py-3">Waiting</th>
                        </tr>
                      </thead>
                      <tbody>
                        {schedule.metrics.map((metric) => (
                          <tr key={metric.pid} className="border-t border-slate-100">
                            <td className="px-4 py-3 font-semibold">{metric.pid}</td>
                            <td className="px-4 py-3">{metric.completion}</td>
                            <td className="px-4 py-3">{metric.turnaround}</td>
                            <td className="px-4 py-3">{metric.waiting}</td>
                          </tr>
                        ))}
                      </tbody>
                    </table>
                  </div>
                </div>
              )}
            </div>

            <aside className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft lg:h-fit">
              <p className="text-sm font-semibold uppercase tracking-[0.24em] text-slate-400">Input format</p>
              <pre className="mt-4 rounded-2xl bg-slate-950 p-4 font-mono text-xs leading-5 text-slate-50">PID,arrival,burst,priority</pre>
              <p className="mt-5 text-sm leading-7 text-slate-600">
                Lower priority number means higher priority. The simulator recalculates completion, turnaround, and waiting times as values change.
              </p>
            </aside>
          </div>
        )}

        {activeLab === 'cn' && (
          <div className="grid gap-8 lg:grid-cols-2">
            <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
              <p className="text-sm font-semibold uppercase tracking-[0.24em] text-slate-400">Subnetting</p>
              <h2 className="mt-2 text-2xl font-semibold text-slate-950">IPv4 CIDR Calculator</h2>
              <input
                value={cidrInput}
                onChange={(event) => setCidrInput(event.target.value)}
                className="mt-5 w-full rounded-2xl border border-slate-200 bg-slate-50 px-4 py-3 font-mono text-sm text-slate-900 outline-none focus:ring-2 focus:ring-sky-500"
              />
              {subnet.error ? (
                <p className="mt-5 rounded-2xl bg-rose-50 p-4 text-sm text-rose-700">{subnet.error}</p>
              ) : (
                <div className="mt-6 grid gap-3 sm:grid-cols-2">
                  {[
                    ['Subnet mask', subnet.mask],
                    ['Wildcard', subnet.wildcard],
                    ['Network', subnet.network],
                    ['Broadcast', subnet.broadcast],
                    ['First host', subnet.firstHost],
                    ['Last host', subnet.lastHost],
                    ['Usable hosts', subnet.usableHosts.toLocaleString()],
                    ['Binary network', subnet.binaryNetwork]
                  ].map(([label, value]) => (
                    <div key={label} className="rounded-2xl bg-slate-50 p-4">
                      <p className="text-xs font-semibold uppercase tracking-[0.16em] text-slate-400">{label}</p>
                      <p className="mt-2 break-words font-mono text-sm text-slate-950">{value}</p>
                    </div>
                  ))}
                </div>
              )}
            </div>

            <div className="rounded-3xl border border-slate-200 bg-white p-6 shadow-soft">
              <p className="text-sm font-semibold uppercase tracking-[0.24em] text-slate-400">Application layer</p>
              <h2 className="mt-2 text-2xl font-semibold text-slate-950">HTTP Request Builder</h2>
              <div className="mt-5 grid gap-4 sm:grid-cols-[140px_1fr]">
                <select
                  value={httpMethod}
                  onChange={(event) => setHttpMethod(event.target.value)}
                  className="rounded-2xl border border-slate-200 bg-slate-50 px-4 py-3 text-sm font-semibold text-slate-900 outline-none focus:ring-2 focus:ring-sky-500"
                >
                  {methods.map((method) => (
                    <option key={method}>{method}</option>
                  ))}
                </select>
                <input
                  value={httpPath}
                  onChange={(event) => setHttpPath(event.target.value)}
                  className="rounded-2xl border border-slate-200 bg-slate-50 px-4 py-3 font-mono text-sm text-slate-900 outline-none focus:ring-2 focus:ring-sky-500"
                />
                <input
                  value={httpHost}
                  onChange={(event) => setHttpHost(event.target.value)}
                  className="sm:col-span-2 rounded-2xl border border-slate-200 bg-slate-50 px-4 py-3 font-mono text-sm text-slate-900 outline-none focus:ring-2 focus:ring-sky-500"
                />
                <textarea
                  value={httpBody}
                  onChange={(event) => setHttpBody(event.target.value)}
                  placeholder='{"topic":"networks"}'
                  className="sm:col-span-2 min-h-28 rounded-2xl border border-slate-200 bg-slate-50 p-4 font-mono text-sm text-slate-900 outline-none focus:ring-2 focus:ring-sky-500"
                />
              </div>
              <pre className="mt-5 min-h-52 whitespace-pre-wrap rounded-2xl bg-slate-950 p-4 font-mono text-sm leading-6 text-slate-50">{httpPreview}</pre>
            </div>
          </div>
        )}
      </section>
    </main>
  );
}

function ResultTable({ columns, rows, title }: { columns: string[]; rows: SqlCell[][]; title: string }) {
  if (columns.length === 0) {
    return <p className="mt-4 rounded-2xl bg-white/70 p-4 text-sm text-slate-600">{title} is empty.</p>;
  }

  return (
    <div className="mt-4 overflow-auto rounded-2xl border border-slate-200 bg-white">
      <table className="w-full text-left text-sm">
        <thead className="bg-slate-50 text-xs uppercase tracking-[0.16em] text-slate-500">
          <tr>
            {columns.map((column) => (
              <th key={column} className="px-4 py-3">{column}</th>
            ))}
          </tr>
        </thead>
        <tbody>
          {rows.length === 0 ? (
            <tr>
              <td className="px-4 py-3 text-slate-500" colSpan={columns.length}>No rows</td>
            </tr>
          ) : (
            rows.map((row, rowIndex) => (
              <tr key={rowIndex} className="border-t border-slate-100">
                {row.map((cell, cellIndex) => (
                  <td key={`${rowIndex}-${cellIndex}`} className="px-4 py-3 font-mono text-xs text-slate-800">{cell === null ? 'NULL' : String(cell)}</td>
                ))}
              </tr>
            ))
          )}
        </tbody>
      </table>
    </div>
  );
}

function difficultyClass(difficulty: string) {
  if (difficulty === 'Easy') return 'bg-green-100 text-green-700';
  if (difficulty === 'Medium') return 'bg-yellow-100 text-yellow-700';
  return 'bg-red-100 text-red-700';
}

function segmentClass(index: number) {
  const colors = [
    'bg-sky-600 text-white',
    'bg-emerald-600 text-white',
    'bg-violet-600 text-white',
    'bg-amber-500 text-slate-950',
    'bg-rose-600 text-white',
    'bg-cyan-600 text-white'
  ];
  return colors[index % colors.length];
}

function buildSchedule(input: string, algorithm: Algorithm, quantum: number): ScheduleResult {
  const processes = parseProcesses(input);
  if (processes.length === 0) {
    return emptySchedule('Add at least one process.');
  }
  const invalid = processes.find((process) => process.burst <= 0 || process.arrival < 0 || process.priority < 0);
  if (invalid) {
    return emptySchedule('Arrival and priority must be 0 or more. Burst time must be greater than 0.');
  }
  return algorithm === 'rr' ? buildRoundRobin(processes, quantum) : buildNonPreemptive(processes, algorithm);
}

function emptySchedule(error?: string): ScheduleResult {
  return { segments: [], metrics: [], averageWaiting: 0, averageTurnaround: 0, error };
}

function parseProcesses(input: string): ProcessItem[] {
  return input
    .split('\n')
    .map((line) => line.trim())
    .filter(Boolean)
    .map((line) => {
      const [pid, arrival, burst, priority] = line.split(',').map((item) => item.trim());
      return {
        pid: pid || 'P?',
        arrival: Number(arrival),
        burst: Number(burst),
        priority: Number(priority)
      };
    })
    .filter((process) => Number.isFinite(process.arrival) && Number.isFinite(process.burst) && Number.isFinite(process.priority));
}

function buildNonPreemptive(processes: ProcessItem[], algorithm: Algorithm): ScheduleResult {
  const pending = [...processes];
  const done = new Set<string>();
  const completion = new Map<string, number>();
  const segments: ScheduleSegment[] = [];
  let time = Math.min(...pending.map((process) => process.arrival));

  while (done.size < pending.length) {
    const available = pending.filter((process) => !done.has(process.pid) && process.arrival <= time);
    if (available.length === 0) {
      const nextArrival = Math.min(...pending.filter((process) => !done.has(process.pid)).map((process) => process.arrival));
      segments.push({ pid: 'Idle', start: time, end: nextArrival });
      time = nextArrival;
      continue;
    }

    const [current] = available.sort((left, right) => {
      if (algorithm === 'sjf' && left.burst !== right.burst) return left.burst - right.burst;
      if (algorithm === 'priority' && left.priority !== right.priority) return left.priority - right.priority;
      if (left.arrival !== right.arrival) return left.arrival - right.arrival;
      return left.pid.localeCompare(right.pid);
    });

    segments.push({ pid: current.pid, start: time, end: time + current.burst });
    time += current.burst;
    completion.set(current.pid, time);
    done.add(current.pid);
  }

  return summarizeSchedule(processes, mergeSegments(segments), completion);
}

function buildRoundRobin(processes: ProcessItem[], quantum: number): ScheduleResult {
  const sorted = [...processes].sort((left, right) => left.arrival - right.arrival || left.pid.localeCompare(right.pid));
  const remaining = new Map(sorted.map((process) => [process.pid, process.burst]));
  const completion = new Map<string, number>();
  const segments: ScheduleSegment[] = [];
  const queue: ProcessItem[] = [];
  let index = 0;
  let time = sorted[0].arrival;

  const enqueueReady = () => {
    while (index < sorted.length && sorted[index].arrival <= time) {
      queue.push(sorted[index]);
      index += 1;
    }
  };

  while (completion.size < sorted.length) {
    enqueueReady();
    if (queue.length === 0) {
      const nextArrival = sorted[index].arrival;
      segments.push({ pid: 'Idle', start: time, end: nextArrival });
      time = nextArrival;
      enqueueReady();
    }

    const current = queue.shift();
    if (!current) continue;
    const currentRemaining = remaining.get(current.pid) || 0;
    const runFor = Math.min(Math.max(1, quantum), currentRemaining);
    segments.push({ pid: current.pid, start: time, end: time + runFor });
    time += runFor;
    remaining.set(current.pid, currentRemaining - runFor);
    enqueueReady();

    if ((remaining.get(current.pid) || 0) > 0) {
      queue.push(current);
    } else {
      completion.set(current.pid, time);
    }
  }

  return summarizeSchedule(sorted, mergeSegments(segments), completion);
}

function summarizeSchedule(processes: ProcessItem[], segments: ScheduleSegment[], completion: Map<string, number>): ScheduleResult {
  const metrics = processes
    .map((process) => {
      const completedAt = completion.get(process.pid) || 0;
      const turnaround = completedAt - process.arrival;
      return {
        pid: process.pid,
        completion: completedAt,
        turnaround,
        waiting: turnaround - process.burst
      };
    })
    .sort((left, right) => left.pid.localeCompare(right.pid));

  const averageWaiting = metrics.reduce((total, item) => total + item.waiting, 0) / metrics.length;
  const averageTurnaround = metrics.reduce((total, item) => total + item.turnaround, 0) / metrics.length;
  return { segments, metrics, averageWaiting, averageTurnaround };
}

function mergeSegments(segments: ScheduleSegment[]) {
  return segments.reduce<ScheduleSegment[]>((merged, segment) => {
    const last = merged[merged.length - 1];
    if (last && last.pid === segment.pid && last.end === segment.start) {
      last.end = segment.end;
      return merged;
    }
    merged.push({ ...segment });
    return merged;
  }, []);
}

function calculateSubnet(source: string): SubnetResult {
  const [ipText, cidrText] = source.trim().split('/');
  const ipNumber = ipToNumber(ipText || '');
  const cidr = Number(cidrText);
  if (ipNumber === null || !Number.isInteger(cidr) || cidr < 0 || cidr > 32) {
    return {
      ip: ipText || '',
      cidr: 0,
      mask: '',
      wildcard: '',
      network: '',
      broadcast: '',
      firstHost: '',
      lastHost: '',
      usableHosts: 0,
      binaryNetwork: '',
      error: 'Enter IPv4 CIDR in the form 192.168.10.34/27.'
    };
  }

  const mask = cidr === 0 ? 0 : (0xffffffff << (32 - cidr)) >>> 0;
  const wildcard = (~mask) >>> 0;
  const network = (ipNumber & mask) >>> 0;
  const broadcast = (network | wildcard) >>> 0;
  const usableHosts = cidr >= 31 ? 0 : Math.max(0, broadcast - network - 1);
  const firstHost = usableHosts > 0 ? numberToIp(network + 1) : numberToIp(network);
  const lastHost = usableHosts > 0 ? numberToIp(broadcast - 1) : numberToIp(broadcast);

  return {
    ip: ipText,
    cidr,
    mask: numberToIp(mask),
    wildcard: numberToIp(wildcard),
    network: numberToIp(network),
    broadcast: numberToIp(broadcast),
    firstHost,
    lastHost,
    usableHosts,
    binaryNetwork: toBinaryIp(network)
  };
}

function ipToNumber(ip: string) {
  const parts = ip.split('.').map(Number);
  if (parts.length !== 4 || parts.some((part) => !Number.isInteger(part) || part < 0 || part > 255)) {
    return null;
  }
  return (((parts[0] << 24) >>> 0) + (parts[1] << 16) + (parts[2] << 8) + parts[3]) >>> 0;
}

function numberToIp(value: number) {
  return [24, 16, 8, 0].map((shift) => (value >>> shift) & 255).join('.');
}

function toBinaryIp(value: number) {
  return [24, 16, 8, 0].map((shift) => ((value >>> shift) & 255).toString(2).padStart(8, '0')).join('.');
}
