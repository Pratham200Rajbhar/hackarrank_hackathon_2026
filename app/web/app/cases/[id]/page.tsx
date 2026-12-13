"use client";
import { use, useEffect, useState } from "react";
import Link from "next/link";

const money = (n: any) => (n == null ? "—" : `$${Number(n).toFixed(2)}`);

export default function Case({ params }: { params: Promise<{ id: string }> }) {
  const { id } = use(params);
  const [c, setC] = useState<any>(null); const [busy, setBusy] = useState(false); const [note, setNote] = useState(""); const [msg, setMsg] = useState("");
  const load = () => fetch(`/api/cases/${id}`).then(r => r.json()).then(setC);
  useEffect(() => { load(); }, [id]);
  if (!c) return <div className="mute">Loading…</div>;
  const review = async () => {
    setBusy(true); setMsg("");
    const r = await fetch(`/api/cases/${id}/review`, { method: "POST" });
    if (!r.ok) setMsg((await r.json()).detail || "Review failed"); await load(); setBusy(false);
  };
  const decide = async (status: string) => {
    await fetch(`/api/cases/${id}/decision`, { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ status, note }) }); load();
  };
  const rv = c.review;
  return (<>
    <div className="mute small"><Link href="/">← All cases</Link></div>
    <h1>{c.case_id} <span className={`tag ${c.confidence}`}>{c.confidence} confidence</span></h1>
    <div className="mute">{c.campaign_id} · ${c.budget_usd} · {c.objective.replace(/_/g, " ")} · limit: {c.secondary} · data as of {c.as_of}</div>

    <div className="card" style={{ marginTop: 16 }}><h2>Request</h2><div className="small">{c.question}</div></div>

    <div className="card"><h2>Proposed plan</h2>
      {c.allocations.length ? <table><thead><tr><th>Ad</th><th>Scope</th><th>Amount</th></tr></thead><tbody>
        {c.allocations.map((a: any, i: number) => <tr key={i}><td>{a.ad_variant_id}</td><td>{a.scope?.scope_id}</td><td>{money(a.allocation_usd)}</td></tr>)}
      </tbody></table> : <div className="mute">Nothing funded.</div>}
      <div className="small" style={{ marginTop: 8 }}>Unallocated: <b>{money(c.unallocated)}</b></div>
      <p className="small">{c.rationale}</p></div>

    {c.flags.length > 0 && <div className="card"><h2>Risks to check</h2>
      {c.flags.map((f: any, i: number) => <div key={i} className={`flag ${f.level}`}>{f.text}</div>)}</div>}

    <div className="card"><div className="bar"><h2 className="grow" style={{ margin: 0 }}>Agent check (Gemini)</h2>
      <button className="ghost" onClick={review} disabled={busy}>{busy ? "Reviewing…" : rv ? "Run again" : "Run agent check"}</button></div>
      {msg && <div className="flag warn">{msg}</div>}
      {rv ? <>
        <p><span className={`tag ${rv.verdict}`}>{rv.verdict.replace(/_/g, " ")}</span>{" "}
          <span className="mute small">Agent's own plan was {rv.verified ? "re-checked by code and is feasible" : `rejected by code: ${rv.reason}`}.</span></p>
        <p className="small">{rv.summary}</p>
        {!rv.summary_numbers_checked && <div className="flag warn">Some numbers in this summary are not in the evidence ({rv.unsupported_numbers.join(", ")}). Treat the wording with care; the plan above is unaffected.</div>}
        {rv.risks?.length > 0 && <ul className="small">{rv.risks.map((r: string, i: number) => <li key={i}>{r}</li>)}</ul>}
      </> : <div className="mute small">The agent proposes its own split from the same evidence. Code verifies every rule before anything counts.</div>}
    </div>

    <div className="card"><h2>Candidates considered</h2><div style={{ overflowX: "auto" }}><table><thead><tr><th>Ad</th><th>Scope</th><th>Eligible</th><th>Cap</th><th>Outcomes</th><th>Cost/outcome</th><th>Secondary %</th><th>Limit met</th></tr></thead><tbody>
      {c.candidates.map((p: any, i: number) => <tr key={i}><td>{p.ad_id}</td><td>{p.scope_id}</td><td>{p.eligible_scope ? "yes" : "no"}</td>
        <td>{p.cap_usd == null ? "none" : money(p.cap_usd)}</td><td>{p.confirmed_outcomes ?? "pending"}</td><td>{p.cost_per_outcome ?? "—"}</td>
        <td>{p.secondary_rate_pct ?? "—"}</td><td>{p.meets_limit === null ? "unsettled" : p.meets_limit ? "yes" : "no"}</td></tr>)}</tbody></table></div></div>

    {(c.creative.length > 0 || c.comparisons.length > 0) && <div className="grid2">
      <div className="card"><h2>Creative ideas</h2>{c.creative.map((r: any, i: number) => <div key={i} className="small" style={{ marginBottom: 8 }}><pre>{JSON.stringify(r, null, 1)}</pre></div>)}{!c.creative.length && <div className="mute small">None.</div>}</div>
      <div className="card"><h2>Comparisons</h2>{c.comparisons.map((r: any, i: number) => <div key={i} className="small" style={{ marginBottom: 8 }}><pre>{JSON.stringify(r, null, 1)}</pre></div>)}{!c.comparisons.length && <div className="mute small">None.</div>}</div></div>}

    <div className="card"><h2>Evidence ({c.evidence.length})</h2><div className="small mute">{c.evidence.map((e: any) => e.source_id).join(" · ")}</div></div>

    <div className="card"><h2>Your decision</h2>
      <div className="bar"><input className="grow" placeholder="Optional note" value={note} onChange={e => setNote(e.target.value)} />
        <button onClick={() => decide("approved")}>Approve</button><button className="ghost" onClick={() => decide("rejected")}>Reject</button></div>
      {c.decision && <div className="small">Current: <span className={`tag ${c.decision.status}`}>{c.decision.status}</span> {c.decision.note}</div>}</div>
  </>);
}
