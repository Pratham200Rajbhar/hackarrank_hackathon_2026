"use client";
import { useEffect, useState } from "react";
import Link from "next/link";

export default function Home() {
  const [items, setItems] = useState<any[] | null>(null); const [err, setErr] = useState("");
  const load = () => fetch("/api/analyses").then(r => { if (!r.ok) throw new Error(); return r.json(); }).then(setItems).catch(() => setErr("Cannot reach the API. Run make run from the workspace root."));
  useEffect(() => { load(); }, []);
  const del = async (id: string) => { if (confirm("Delete this analysis?")) { try { const r = await fetch(`/api/analyses/${id}`, { method: "DELETE" }); if (!r.ok) throw new Error(); load(); } catch { setErr("Could not delete the analysis. Refresh to retry."); } } };
  if (err) return <div className="card">{err}</div>;
  if (!items) return <div className="mute">Loading…</div>;
  return (<>
    <div className="bar"><div className="grow"><h1>Your analyses</h1><div className="mute">Upload your own campaign results, set a budget and rules, get a plan you can check.</div></div>
      </div>
    {items.length === 0 ? <div className="card empty"><h2>Nothing here yet</h2><p className="mute">Start with your own CSV, or load the built-in sample to see how it works.</p><Link className="primary" href="/new">Start an analysis →</Link></div> :
      <div className="card"><table className="records"><thead><tr><th>Title</th><th>Budget</th><th>Placements funded</th><th>Confidence</th><th>Unallocated</th><th></th></tr></thead><tbody>
        {items.map(a => <tr className="row" key={a.id}><td data-label="Title"><Link href={`/analyses/${a.id}`}>{a.title}</Link></td>
          <td data-label="Budget">${a.plan.settings.budget}</td><td data-label="Funded">{a.plan.allocations.length}</td>
          <td data-label="Confidence"><span className={`tag ${a.plan.confidence}`}>{a.plan.confidence}</span></td>
          <td data-label="Unallocated">${a.plan.unallocated.toLocaleString("en-US")}</td>
          <td data-label="Actions"><button className="ghost" onClick={() => del(a.id)}>Delete</button></td></tr>)}</tbody></table></div>}
  </>);
}
