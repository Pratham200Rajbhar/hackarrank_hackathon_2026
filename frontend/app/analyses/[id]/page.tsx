"use client";
import { use, useEffect, useState } from "react";
import Link from "next/link";
import { Icon } from "../../icons";

const money = (n: any) => (n == null ? "—" : `$${Number(n).toLocaleString(undefined, { minimumFractionDigits: 2, maximumFractionDigits: 2 })}`);

export default function Analysis({ params }: { params: Promise<{ id: string }> }) {
  const { id } = use(params);
  const [a, setA] = useState<any>(null)
  const [error, setError] = useState("");
  useEffect(() => {
    const controller = new AbortController();
    setA(null); setError("");
    fetch(`/api/analyses/${id}`, { signal: controller.signal })
      .then(async response => {
        if (response.status === 404) throw new Error("This analysis was deleted or could not be found.");
        if (!response.ok) throw new Error("The analysis could not be loaded.");
        return response.json();
      })
      .then(setA)
      .catch(e => { if (!controller.signal.aborted) setError(e.message); });
    return () => controller.abort();
  }, [id]);
  if (error) return <div className="card" role="alert">{error} <Link href="/">Back to analyses</Link></div>;
  if (!a) return <div className="mute">Loading…</div>;
  const p = a.plan, ai = p.ai, st = a.settings;
  const label = (id: string) => ai?.source_labels?.[id] || id;
  const explain = (text: string) => text.replace(/\brow[ _](\d+)\b/gi, (raw, n) => ai?.source_labels?.[`row_${n}`] || raw);
  const strategy: Record<string,string> = { objective: "Optimize for the goal", limited_scale: "Limit spend to historical levels", strong_samples: "Require stronger samples" };
  return (<>
    <div className="bar"><Link className="grow" href="/">← All analyses</Link><Link href={`/new?from=${id}`} className="secondary">Adjust settings</Link></div>
    <h1>{a.title} <span className={`tag ${p.confidence}`}>{p.confidence} confidence</span></h1>
    <div className="mute">Budget {money(p.settings.budget)}{st.funding_group && ` · Group ${st.funding_group}`} · Goal {p.settings.objective.replace(/_/g, " ")}{p.settings.guardrail ? ` · ${st.guardrail_name} ${p.settings.guardrail}` : ""}</div>

    <section className="insight">
      <div className="eyebrow">{ai ? "Gemini · " + strategy[ai.strategy] : "Local analysis"}</div>
      <h2>{Number((100*p.totals.spent/p.settings.budget).toFixed(2))}% of budget allocated</h2>
      {ai && <p>{explain(ai.explanation)}</p>}
      <div className="allocation" role="img" aria-label={`${money(p.totals.spent)} funded, ${money(p.unallocated)} unallocated`}>
        {p.allocations.map((x:any,i:number) => <span key={i} title={x.name + " · " + x.group + " · " + money(x.amount)} style={{width: (100*x.amount/p.settings.budget)+"%"}}/>)}
      </div>
      <div className="spread"><strong>{p.allocations.length} {p.allocations.length === 1 ? "placement" : "placements"} funded</strong><span>{money(p.unallocated)} unallocated</span></div>
    </section>
    <div className="stats">
      <div className="stat"><b>{money(p.totals.spent)}</b>to spend</div>
      <div className="stat"><b>{p.totals.expected_outcomes}</b>expected outcomes</div>
      <div className="stat"><b>{p.totals.blended_cost_per_outcome == null ? "—" : money(p.totals.blended_cost_per_outcome)}</b>avg cost per outcome</div>
      {p.totals.expected_net_value != null && <div className="stat"><b>{money(p.totals.expected_net_value)}</b>expected net value</div>}
      <div className="stat"><b>{money(p.unallocated)}</b>unallocated</div></div>


    <div className="card"><div className="bar"><h2 className="grow" style={{ margin: 0 }}>Recommended plan</h2><a className="secondary" href={`/api/analyses/${id}/plan.csv`}><Icon name="download"/>Download CSV</a></div>
      {p.allocations.length ? <table className="records"><thead><tr><th>Placement</th><th>Group</th><th>Amount</th><th>Cost / outcome</th><th>Expected outcomes</th><th>{st.guardrail_name}</th></tr></thead><tbody>
        {p.allocations.map((x: any, i: number) => <tr key={i}><td data-label="Placement">{x.name}</td><td data-label="Group">{x.group}</td><td data-label="Amount">{money(x.amount)}</td><td data-label="Cost / outcome">{money(x.cost_per_outcome)}</td><td data-label="Expected outcomes">{x.expected_outcomes}</td><td data-label={st.guardrail_name}>{x.guardrail_rate_pct == null ? "—" : `${x.guardrail_rate_pct}%`}</td></tr>)}</tbody></table>
        : <div className="mute">Nothing could be funded. See why below.</div>}
      <div className="small mute" style={{ marginTop: 8 }}>Estimates use past costs per outcome up to each spending cap. Actual costs may rise as spending increases.</div></div>

    {p.flags.length > 0 && <div className="card"><h2>Risks to check</h2>{p.flags.map((f: any, i: number) => <div key={i} className={`flag ${f.level}`}>{f.text}</div>)}</div>}

    {p.excluded.length > 0 && <div className="card"><h2>Not funded, and why</h2><table className="records"><tbody>{p.excluded.map((e: any, i: number) => <tr key={i}><td data-label="Placement">{e.name}</td><td data-label="Group">{e.group}</td><td data-label="Reason" className="mute">{explain(e.reason)}</td></tr>)}</tbody></table></div>}

    {ai && <div className="card">
      <h2>{p.allocations.length ? "Next experiment" : "Before you spend"}</h2><p>{explain(ai.next_test)}</p>
      <details open={!!ai.image_check || ai.checks.length > 0}><summary>Brief and placement checks</summary>
        {ai.brief && <p className="mute">{ai.brief}</p>}
        {ai.image_check && <div className="checkline"><strong>Image · {label(ai.image_check.placement)}</strong>
          <span className={`tag ${ai.image_check.status === "meets" ? "high" : "warn"}`}>{ai.image_check.status}</span>
          <div>{ai.image_check.observation}</div></div>}
        {ai.checks.map((c:any) => <div className="checkline" key={c.placement + c.requirement}><strong>{label(c.placement)}</strong>
          <span className={`tag ${c.status==="meets"?"high":"warn"}`}>Brief · {c.status}</span>
          <div>{explain(c.observation)}</div></div>)}
        <p className="small mute">The budget and numeric limits are checked separately.</p>
      </details>
      <details><summary>Compare strategies before brief restrictions</summary>
        <table className="records"><thead><tr><th>Strategy</th><th>Spend</th><th>Expected outcomes</th></tr></thead>
        <tbody>{Object.entries(ai.alternatives).map(([key,v]:[string,any]) => <tr key={key}><td data-label="Strategy">{strategy[key]}</td><td data-label="Spend">{money(v.spent)}</td><td data-label="Expected outcomes">{v.expected_outcomes}</td></tr>)}</tbody></table>
      </details>
      <details><summary>Evidence and model review</summary>
        <p>Evidence · {ai.sources.map(label).join(", ")}</p>
        <p>{explain(ai.audit)}</p>
        <p className="small mute">{ai.model} · {ai.calls.length} calls · estimated ${ai.estimated_cost_usd.toFixed(4)}</p>
      </details>
    </div>}

  </>);
}
