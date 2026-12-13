"use client";
import { useEffect, useState } from "react";
import Link from "next/link";

export default function Home() {
  const [items, setItems] = useState<any[] | null>(null); const [err, setErr] = useState("");
  const load = () => fetch("/api/analyses").then(r => r.json()).then(setItems).catch(() => setErr("Cannot reach the API. Start it with: uvicorn main:app --port 8000 (in apps/api)."));
  useEffect(() => { load(); }, []);
  const del = async (id: string) => { if (confirm("Delete this analysis?")) { await fetch(`/api/analyses/${id}`, { method: "DELETE" }); load(); } };
  if (err) return <div className="card">{err}</div>;
  if (!items) return <div className="mute">Loading…</div>;
  return (<>
    <div className="bar"><div className="grow"><h1>Your analyses</h1><div className="mute">Upload your own campaign results, set a budget and rules, get a plan you can check.</div></div>
      <Link href="/new"><button>New analysis</button></Link></div>
    {items.length === 0 ? <div className="card empty"><h2>Nothing here yet</h2><p className="mute">Start with your own CSV, or load the built-in sample to see how it works.</p><Link href="/new"><button>Start an analysis</button></Link></div> :
      <div className="card"><table><thead><tr><th>Title</th><th>Budget</th><th>Funded</th><th>Confidence</th><th>Decision</th><th></th></tr></thead><tbody>
        {items.map(a => <tr className="row" key={a.id}><td><Link href={`/analyses/${a.id}`}>{a.title}</Link></td>
          <td>${a.plan.settings.budget}</td><td>{a.plan.allocations.length}</td>
          <td><span className={`tag ${a.plan.confidence}`}>{a.plan.confidence}</span></td>
          <td><span className={`tag ${a.decision?.status || "pending"}`}>{a.decision?.status || "pending"}</span></td>
          <td><button className="ghost" onClick={() => del(a.id)}>Delete</button></td></tr>)}</tbody></table></div>}
  </>);
}
