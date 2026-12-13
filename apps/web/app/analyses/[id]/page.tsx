"use client";
import { use, useEffect, useState } from "react";
import Link from "next/link";

const money = (n: any) => (n == null ? "—" : `$${Number(n).toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`);

export default function Analysis({ params }: { params: Promise<{ id: string }> }) {
  const { id } = use(params);
  const [a, setA] = useState<any>(null); const [health, setHealth] = useState<any>({}); const [busy, setBusy] = useState(false); const [msg, setMsg] = useState(""); const [note, setNote] = useState("");
  const load = () => fetch(`/api/analyses/${id}`).then(r => r.json()).then(setA);
  useEffect(() => { load(); fetch("/api/health").then(r => r.json()).then(setHealth); }, [id]);
  if (!a) return <div className="mute">Loading…</div>;
  const p = a.plan, rv = a.review, st = a.settings;
  const review = async () => { setBusy(true); setMsg(""); const r = await fetch(`/api/analyses/${id}/review`, { method: "POST" }); if (!r.ok) setMsg((await r.json()).detail || "AI check failed"); await load(); setBusy(false); };
  const decide = async (status: string) => { await fetch(`/api/analyses/${id}/decision`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ status, note }) }); load(); };
  return (<>
    <div className="mute small"><Link href="/">← All analyses</Link></div>
    <h1>{a.title} <span className={`tag ${p.confidence}`}>{p.confidence} confidence</span></h1>
    <div className="mute">Budget {money(p.settings.budget)} · goal: {p.settings.objective.replace(/_/g, " ")}{p.settings.guardrail ? ` · ${st.guardrail_name} ${p.settings.guardrail}` : ""}</div>

    <div className="stats">
      <div className="stat"><b>{money(p.totals.spent)}</b>to spend</div>
      <div className="stat"><b>{p.totals.expected_outcomes}</b>expected outcomes</div>
      <div className="stat"><b>{p.totals.blended_cost_per_outcome == null ? "—" : money(p.totals.blended_cost_per_outcome)}</b>avg cost per outcome</div>
      {p.totals.expected_net_value != null && <div className="stat"><b>{money(p.totals.expected_net_value)}</b>expected net value</div>}
      <div className="stat"><b>{money(p.unallocated)}</b>unallocated</div></div>

    <div className="card"><div className="bar"><h2 className="grow" style={{ margin: 0 }}>Recommended plan</h2><a href={`/api/analyses/${id}/plan.csv`}>Download CSV</a></div>
      {p.allocations.length ? <table><thead><tr><th>Placement</th><th>Group</th><th>Amount</th><th>Cost / outcome</th><th>Expected outcomes</th><th>{st.guardrail_name}</th></tr></thead><tbody>
        {p.allocations.map((x: any, i: number) => <tr key={i}><td>{x.name}</td><td>{x.group}</td><td>{money(x.amount)}</td><td>{money(x.cost_per_outcome)}</td><td>{x.expected_outcomes}</td><td>{x.guardrail_rate_pct == null ? "—" : `${x.guardrail_rate_pct}%`}</td></tr>)}</tbody></table>
        : <div className="mute">Nothing could be funded. See why below.</div>}
      <div className="small mute" style={{ marginTop: 8 }}>Assumes cost per outcome stays the same as in your history, up to each cap. It usually rises when you scale, see the risks.</div></div>

    {p.flags.length > 0 && <div className="card"><h2>Risks to check</h2>{p.flags.map((f: any, i: number) => <div key={i} className={`flag ${f.level}`}>{f.text}</div>)}</div>}

    {p.excluded.length > 0 && <div className="card"><h2>Not funded, and why</h2><table><tbody>{p.excluded.map((e: any, i: number) => <tr key={i}><td>{e.name}</td><td>{e.group}</td><td className="mute">{e.reason}</td></tr>)}</tbody></table></div>}

    <div className="card"><div className="bar"><h2 className="grow" style={{ margin: 0 }}>AI check (Gemini)</h2>
      <button className="ghost" onClick={review} disabled={busy || !health.llm}>{busy ? "Checking…" : rv ? "Run again" : "Run AI check"}</button></div>
      {!health.llm && <div className="small mute">Off. The server needs a GEMINI_API_KEY to use this. The plan above does not depend on it.</div>}
      {msg && <div className="flag warn">{msg}</div>}
      {rv ? <><p><span className={`tag ${rv.verdict}`}>{rv.verdict.replace(/_/g, " ")}</span> <span className="mute small">{rv.verified ? "The AI's own split passed every rule check." : `The AI's own split was rejected by the rule checker: ${rv.reason}.`}</span></p>
        <p className="small">{rv.summary}</p>
        {rv.unsupported_numbers?.length > 0 && <div className="flag warn">Numbers in this summary are not in your data ({rv.unsupported_numbers.join(", ")}). Trust the plan table, not the wording.</div>}
        {rv.risks?.length > 0 && <ul className="small">{rv.risks.map((x: string, i: number) => <li key={i}>{x}</li>)}</ul>}</>
        : health.llm && <div className="small mute">The AI proposes its own split from your data. Code re-checks every rule, so it can only disagree, never override.</div>}</div>

    <div className="card"><h2>Your decision</h2>
      <div className="bar"><input className="grow" placeholder="Optional note" value={note} onChange={e => setNote(e.target.value)} />
        <button onClick={() => decide("approved")}>Approve</button><button className="ghost" onClick={() => decide("rejected")}>Reject</button></div>
      {a.decision && <div className="small">Current: <span className={`tag ${a.decision.status}`}>{a.decision.status}</span> {a.decision.note}</div>}</div>
  </>);
}
