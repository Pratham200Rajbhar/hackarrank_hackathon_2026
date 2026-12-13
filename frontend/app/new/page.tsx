"use client";
import { useEffect, useState } from "react";
import { useRouter } from "next/navigation";

export default function New() {
  const r = useRouter();
  const [title, setTitle] = useState(""); const [csv, setCsv] = useState("");
  const [budget, setBudget] = useState("1000"); const [objective, setObjective] = useState("cost_per_outcome");
  const [useGuard, setUseGuard] = useState(true); const [gname, setGname] = useState("refund rate"); const [gop, setGop] = useState("<="); const [gpct, setGpct] = useState("5");
  const [value, setValue] = useState(""); const [incentive, setIncentive] = useState("0");
  const [check, setCheck] = useState<any>(null); const [errs, setErrs] = useState<string[]>([]); const [busy, setBusy] = useState(false);

  useEffect(() => {
    if (!csv.trim()) { setCheck(null); return; }
    const t = setTimeout(() => fetch("/api/validate", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify({ csv }) }).then(x => x.json()).then(setCheck), 300);
    return () => clearTimeout(t);
  }, [csv]);

  const sample = async () => { setCsv(await (await fetch("/api/sample.csv")).text()); setTitle(t => t || "Sample analysis"); setBudget("2000"); setGpct("5"); };
  const file = async (f?: File) => { if (f) { setCsv(await f.text()); setTitle(t => t || f.name.replace(/\.csv$/i, "")); } };
  const submit = async () => {
    setBusy(true); setErrs([]);
    const body = { title, csv, settings: { budget: Number(budget), objective, guardrail_op: gop, guardrail_pct: useGuard ? Number(gpct) : null, guardrail_name: gname,
      outcome_value: objective === "net_value" ? Number(value) : null, incentive_cost: Number(incentive || 0) } };
    const res = await fetch("/api/analyses", { method: "POST", headers: { "Content-Type": "application/json" }, body: JSON.stringify(body) });
    const j = await res.json();
    if (res.ok) r.push(`/analyses/${j.id}`); else { const d = j.detail; setErrs(d?.errors || [typeof d === "string" ? d : "Something is wrong with the input."]); setBusy(false); }
  };
  const bad = check?.errors?.length > 0;

  return (<>
    <h1>New analysis</h1><div className="mute">Everything stays on your machine unless you turn on the AI check.</div>
    <div className="card" style={{ marginTop: 16 }}><h2>1. Your campaign results</h2>
      <div className="bar"><input type="file" accept=".csv,text/csv" onChange={e => file(e.target.files?.[0])} />
        <button className="ghost" onClick={sample}>Load sample</button><a href="/api/template.csv" download="template.csv">Download template</a></div>
      <textarea className="csv" placeholder={"name,group,spend,outcomes,guardrail_bad,guardrail_total,max_spend,group_cap,eligible"} value={csv} onChange={e => setCsv(e.target.value)} />
      <details className="small mute" style={{ marginTop: 8 }}><summary>What do the columns mean?</summary>
        <ul><li><b>name</b>: the ad, creative or channel. <b>group</b>: market or channel; groups can share a cap.</li>
          <li><b>spend</b> and <b>outcomes</b>: what you spent and the confirmed results it produced (leave outcomes blank if not reported yet).</li>
          <li><b>guardrail_bad / guardrail_total</b>: events that hurt you (refunds, uninstalls, late orders) out of the base they are measured on. Blank = not settled yet, so it will not be funded.</li>
          <li><b>max_spend</b>: cap for this row. <b>group_cap</b>: cap shared by the group. Blank = no cap. <b>eligible</b>: yes or no.</li></ul></details>
      {check?.errors?.map((e: string, i: number) => <div key={i} className="err small">{e}</div>)}
      {check && !bad && <div className="small mute" style={{ marginTop: 8 }}>{check.rows.length} rows read OK.</div>}
    </div>
    <div className="card"><h2>2. Your goal and rules</h2>
      <div className="row2">
        <div className="field"><label>Title</label><input value={title} onChange={e => setTitle(e.target.value)} placeholder="e.g. March budget" /></div>
        <div className="field"><label>Budget to allocate ($)</label><input type="number" min="0" value={budget} onChange={e => setBudget(e.target.value)} /></div>
        <div className="field"><label>Goal</label><select value={objective} onChange={e => setObjective(e.target.value)}>
          <option value="cost_per_outcome">Lowest cost per outcome</option><option value="max_outcomes">Most outcomes for the budget</option><option value="net_value">Highest net value</option></select></div>
        {objective === "net_value" && <><div className="field"><label>Value per outcome ($)</label><input type="number" value={value} onChange={e => setValue(e.target.value)} /></div>
          <div className="field"><label>Extra cost per outcome ($)</label><input type="number" value={incentive} onChange={e => setIncentive(e.target.value)} /></div></>}
      </div>
      <label className="small"><input type="checkbox" checked={useGuard} onChange={e => setUseGuard(e.target.checked)} /> Enforce a safety limit (guardrail)</label>
      {useGuard && <div className="row2" style={{ marginTop: 8 }}>
        <div className="field"><label>Name</label><input value={gname} onChange={e => setGname(e.target.value)} /></div>
        <div className="field"><label>Must stay</label><select value={gop} onChange={e => setGop(e.target.value)}><option value="<=">at or below</option><option value=">=">at or above</option></select></div>
        <div className="field"><label>Limit (%)</label><input type="number" value={gpct} onChange={e => setGpct(e.target.value)} /></div></div>}
    </div>
    {errs.map((e, i) => <div key={i} className="flag warn">{e}</div>)}
    <button onClick={submit} disabled={busy || !csv.trim() || bad || !Number(budget)}>{busy ? "Working…" : "Build plan"}</button>
  </>);
}
