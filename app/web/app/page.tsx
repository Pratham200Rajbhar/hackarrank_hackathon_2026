"use client";
import { useEffect, useMemo, useState } from "react";
import Link from "next/link";

export default function Home() {
  const [cases, setCases] = useState<any[]>([]); const [stats, setStats] = useState<any>(null);
  const [q, setQ] = useState(""); const [conf, setConf] = useState("all"); const [dec, setDec] = useState("all");
  const [err, setErr] = useState("");
  useEffect(() => {
    Promise.all([fetch("/api/cases").then(r => r.json()), fetch("/api/stats").then(r => r.json())])
      .then(([c, s]) => { setCases(c); setStats(s); }).catch(() => setErr("Cannot reach the API. Is the backend running on port 8000?"));
  }, []);
  const rows = useMemo(() => cases.filter(c => (conf === "all" || c.confidence === conf) && (dec === "all" || c.decision === dec) && c.case_id.includes(q.trim())), [cases, q, conf, dec]);
  if (err) return <div className="card">{err}</div>;
  return (<>
    <h1>Cases</h1><div className="mute">Review each plan, its evidence and the agent's check, then approve or reject.</div>
    {stats && <div className="stats">
      <div className="stat"><b>{stats.total}</b>cases</div>
      <div className="stat"><b>{stats.high}</b>high confidence</div>
      <div className="stat"><b>{stats.medium}</b>medium</div>
      <div className="stat"><b>{stats.low}</b>low</div>
      <div className="stat"><b>{stats.approved}</b>approved</div>
      <div className="stat"><b>{stats.reviewed}</b>agent-reviewed</div></div>}
    <div className="card"><div className="bar">
      <input placeholder="Search case id" value={q} onChange={e => setQ(e.target.value)} />
      <select value={conf} onChange={e => setConf(e.target.value)}><option value="all">All confidence</option><option>high</option><option>medium</option><option>low</option></select>
      <select value={dec} onChange={e => setDec(e.target.value)}><option value="all">All decisions</option><option>pending</option><option>approved</option><option>rejected</option></select>
      <span className="grow" /><span className="mute small">{rows.length} shown</span></div>
      <table><thead><tr><th>Case</th><th>Budget</th><th>Objective</th><th>Funded</th><th>Confidence</th><th>Agent check</th><th>Decision</th></tr></thead><tbody>
        {rows.slice(0, 200).map(c => <tr className="row" key={c.case_id}>
          <td><Link href={`/cases/${c.case_id}`}>{c.case_id}</Link></td><td>${c.budget_usd}</td><td>{c.objective.replace(/_/g, " ")}</td>
          <td>{c.funded}</td><td><span className={`tag ${c.confidence}`}>{c.confidence}</span></td>
          <td>{c.review ? <span className={`tag ${c.review}`}>{c.review.replace(/_/g, " ")}</span> : <span className="mute">—</span>}</td>
          <td><span className={`tag ${c.decision}`}>{c.decision}</span></td></tr>)}
      </tbody></table>{rows.length > 200 && <div className="mute small" style={{ marginTop: 8 }}>Showing first 200. Use search or filters.</div>}
    </div></>);
}
