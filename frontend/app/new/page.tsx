"use client";
import {useEffect, useRef, useState} from "react";
import {useRouter} from "next/navigation";
import {Icon} from "../icons";
import {Amount, GoalPicker, goals, Preview, Section} from "./inputs";

const metrics = ["Refund rate", "Return rate", "Uninstall rate", "Late delivery rate", "Completion rate"];
const briefOptions = ["Keep spend within historical levels.", "Require at least 30 confirmed outcomes per placement."];
const columns = "name,group,spend,outcomes,guardrail_bad,guardrail_total,max_spend,group_cap,eligible";
const dollars = new Intl.NumberFormat("en-US",{style:"currency", currency:"USD",maximumFractionDigits:2, minimumFractionDigits:0});

function readImage(file:File) {
  return new Promise<string>((resolve,reject)=>{
    const reader=new FileReader();
    reader.onload=()=>resolve(String(reader.result));
    reader.onerror=reject;
    reader.readAsDataURL(file);
  });
}

export default function New() {
  const router=useRouter();
  const uploader=useRef<HTMLInputElement>(null);
  const [loading,setLoading]=useState(false);
  const [busy,setBusy]=useState(false);
  const [errors,setErrors]=useState<string[]>([]);
  const [source,setSource]=useState("");
  const [csv,setCsv]=useState("");
  const [typing,setTyping]=useState(false);
  const [drag,setDrag]=useState(false);
  const [check,setCheck]=useState<any>(null);
  const [title,setTitle]=useState("");
  const [budget,setBudget]=useState("1000");
  const [goal,setGoal]=useState("cost_per_outcome");
  const [group,setGroup]=useState("");
  const [value,setValue]=useState("50");
  const [cost,setCost]=useState("0");
  const [guard,setGuard]=useState(true);
  const [metric,setMetric]=useState(metrics[0]);
  const [custom,setCustom]=useState(false);
  const [op,setOp]=useState("<=");
  const [pct,setPct]=useState("5");
  const [ai,setAI]=useState(false);
  const [brief,setBrief]=useState("");
  const [image,setImage]=useState<File|null>(null);
  const [placement,setPlacement]=useState("");
  const [hasKey,setHasKey]=useState<boolean|null>(null);

  useEffect(()=>{
    const ctrl=new AbortController();
    const signal=ctrl.signal;
    fetch("/api/health",{signal}).then(r=>r.json()).then(h=>setHasKey(h.llm)).catch(()=>{});
    const from=new URLSearchParams(location.search).get("from");
    if(from){
      setLoading(true);
      fetch("/api/analyses/"+encodeURIComponent(from),{signal}).then(async r=>{
        if(!r.ok) throw Error();
        const a=await r.json();
        if(signal.aborted) return;
        const s=a.settings;
        setCsv(a.csv); setSource(a.title); setTitle(a.title+" · Copy");
        setBudget(String(s.budget)); setGoal(s.objective);
        setGroup(s.funding_group||"");
        setValue(String(s.outcome_value??50)); setCost(String(s.incentive_cost??0));
        setGuard(s.guardrail_pct!=null); setPct(String(s.guardrail_pct??5)); setOp(s.guardrail_op);
        const name=metrics.find(m=>m.toLowerCase()===s.guardrail_name.toLowerCase());
        setMetric(name||s.guardrail_name); setCustom(!name);
        setBrief(a.plan.ai?.brief||"");
      }).catch(()=>{if(!signal.aborted)setErrors(["Could not load that analysis. Choose another data source."]);})
      .finally(()=>{if(!signal.aborted)setLoading(false);});
    }
    return ()=>ctrl.abort();
  },[]);

  useEffect(()=>{
    if(!csv.trim()) return;
    const ctrl=new AbortController();
    const timer=setTimeout(async()=>{
      try {
        const res=await fetch("/api/validate",{method:"POST",signal:ctrl.signal,headers:{"Content-Type":"application/json"},body:JSON.stringify({csv})});
        if(!res.ok) throw Error();
        const data=await res.json();
        if(!ctrl.signal.aborted) setCheck(data);
      } catch {if(!ctrl.signal.aborted)setCheck({errors:["Could not validate these results. Check your connection and try again."]});}
    },200);
    return ()=>{ctrl.abort();clearTimeout(timer);};
  },[csv]);

  function updateCsv(text:string, label:string) {
    if(csv!==text) {
      setCheck(null);
      setGroup("");
    }
    setCsv(text); setSource(label); setPlacement("");setErrors([]);
  }
  async function loadData(file?:File) {
    if(loading||busy) return;
    setLoading(true);
    try {
      if(file && !file.name.toLowerCase().endsWith(".csv")) throw Error("Choose a CSV file.");
      const data=file ? await file.text() : await fetch("/api/sample.csv").then(r=>{
        if(!r.ok) throw Error("Sample unavailable. Please retry.");
        return r.text();
      });
      if(!data.trim()) throw Error("Your file is empty. Choose a CSV with campaign results.");
      updateCsv(data,file ? file.name.replace(/\.csv$/i,"") : "Sample campaign");
      setTyping(false);
    } catch(e){setErrors([e instanceof Error?e.message:"Could not read the file."]);}
    finally{setLoading(false);}
  }

  const rows=check?.rows||[];
  const valid=check?.errors?.length===0 && rows.length>0;
  const groupNames=Array.from(new Set<string>(rows.map((x:any)=>x.group)));
  const goalName=goals.find(g=>g.id===goal)?.name;
  const defaultName=source||"Campaign analysis";
  const issue=!valid ? (csv.trim() ? (check?"Fix the data errors to continue.":"Checking your data…"):"Add campaign results to get started.")
    : +budget<=0?"Enter a budget above zero."
    : +budget>1e15 || !/^\d*(\.\d{0,2})?$/.test(budget)?"Enter a budget up to $1 quadrillion with at most two decimal places."
    : goal==="net_value" && (+value<=0 || +cost<0)?"Set a positive outcome value and a nonnegative cost."
    : guard && (!metric.trim() || !pct || +pct<0 || +pct>100)?"Choose a metric and a limit from 0 to 100%."
    : ai && hasKey===false?"Set GEMINI_API_KEY in backend/.env and restart the app."
    : ai && brief.length>6000?"Shorten the brief to 6,000 characters."
    : ai && image && (!brief.trim() || !placement)?"Choose the image placement and describe its requirements.":"";

  async function submit(){
    if(issue||loading||busy)return;
    setBusy(true);setErrors([]);
    try {
      const attachment=ai && image ? await readImage(image) : "";
      const body={
        title:title.trim()||defaultName,csv,use_gemini:ai,brief:ai?brief.trim():"",
        creative:attachment,creative_row:attachment?placement:"",
        settings:{budget:+budget,objective:goal,funding_group:group||null,guardrail_op:op,guardrail_pct:guard?+pct:null,
          guardrail_name:metric.trim(),outcome_value:goal==="net_value"?+value:null,incentive_cost:goal==="net_value"?+cost:0}
      };
      const res=await fetch("/api/analyses",{method:"POST",headers:{"Content-Type":"application/json"},body:JSON.stringify(body)});
      const data=await res.json();
      if(res.ok){router.push("/analyses/"+data.id);return;}
      const d=data.detail;
      setErrors(Array.isArray(d)?d.map(x=>x.loc.at(-1)+" · "+x.msg):d?.errors||[typeof d==="string"?d:"Check your input."]);
    }catch{setErrors(["Analysis interrupted. Check the server and try again."]);}
    setBusy(false);
  }

  return <>
    <div className="intro">
      <h1>New analysis</h1>
      <p>Choose your campaign data and see where to spend your budget.</p>
    </div>
    <div className="builder">
      <fieldset disabled={busy||loading}>
        <Section num={1} title="Campaign data">
          <div className="modes">
            <button aria-pressed={!typing && source!=="Sample campaign"} onClick={()=>uploader.current?.click()}><Icon name="upload"/>Upload CSV</button>
            <button aria-pressed={typing} onClick={()=>setTyping(true)}><Icon name="edit"/>Paste or type</button>
            <button aria-pressed={!typing && source==="Sample campaign"} onClick={()=>loadData()}><Icon name="sheet"/>Load sample</button>
          </div>
          <input hidden aria-label="Choose CSV file" ref={uploader} type="file" accept=".csv,text/csv" onChange={e=>{const f=e.target.files?.[0]; if(f)loadData(f);e.target.value="";}}/>
          {typing ? <>
            <textarea aria-label="Campaign results CSV" className="csv" value={csv} onChange={e=>updateCsv(e.target.value,"Custom campaign")} placeholder={columns+"\nSearch,US,400,60,2,100,550,,yes"}/>
            <div className="spread"><button className="text" onClick={()=>updateCsv(columns+"\n"+csv,"Custom campaign")} disabled={csv.startsWith("name,")}>Insert headers</button>
              <button className="text" onClick={()=>setTyping(false)}>Close editor</button></div>
          </> : !csv.trim() && <button className={"drop"+(drag?" drag":"")} onClick={()=>uploader.current?.click()}
            onDragOver={e=>{e.preventDefault();setDrag(true);}} onDragLeave={()=>setDrag(false)}
            onDrop={e=>{e.preventDefault();setDrag(false);const f=e.dataTransfer.files[0];if(f)loadData(f);}}>
            <span className="upload-icon"><Icon name="upload" size={22}/></span>
            <b>Drop a CSV here or <span>browse files</span></b>
            <small>Include placement name, spend and outcomes</small>
          </button>}
          {csv.trim() && <div className="spread fileline">
            <strong>{source}</strong>
            <button className="text" onClick={()=>{updateCsv("","");setTyping(false);}}><Icon name="close" size={15}/>Clear</button>
          </div>}
          <div aria-live="polite">
            {check?.errors?.slice(0,5).map((e:string,i:number)=><div className="err" key={i}>{e}</div>)}
            {valid && <div className="valid"><Icon name="check"/>{rows.length} {rows.length===1?"placement":"placements"} · {groupNames.length} {groupNames.length===1?"group":"groups"}</div>}
          </div>
          {valid && !typing && <Preview rows={rows}/>}
          <div className="help">
            <details><summary>CSV format</summary>
              <p>Use <b>name</b>, <b>spend</b> and <b>outcomes</b>. Leave unconfirmed outcomes blank.</p>
              <p>Use <b>group</b> for markets or channels. Optional <b>max_spend</b> and <b>group_cap</b> limit spend. Set <b>eligible</b> to yes or no.</p>
              <p>For a safety limit, supply <b>guardrail_bad</b> (event count) and <b>guardrail_total</b> (base). Rows without both counts are held back when the limit is on.</p>
            </details>
            <a href="/api/template.csv" download="template.csv"><Icon name="download" size={15}/>Download template</a>
          </div>
        </Section>

        <Section num={2} title="Budget and goal">
          <div className="pair">
            <label className="field">Analysis name <small>Optional</small>
              <input aria-label="Analysis name" placeholder={defaultName} value={title} onChange={e=>setTitle(e.target.value)}/>
            </label>
            <Amount label="Budget (USD)" value={budget} change={setBudget} presets={[500,1000,2000,5000]}/>
          </div>
          {valid && groupNames.length>1 && <label className="field">Funding group
            <select aria-label="Funding group" value={group} onChange={e=>setGroup(e.target.value)}>
              <option value="">All groups</option>
              {groupNames.map(g=><option key={g} value={g}>{g}</option>)}
            </select>
          </label>}
          <h3>What matters most?</h3>
          <GoalPicker goal={goal} change={setGoal}/>
          {goal==="net_value" && <div className="pair extra">
            <Amount label="Value per outcome" value={value} change={setValue} presets={[10,25,50,100]}/>
            <Amount label="Extra cost per outcome" value={cost} change={setCost} presets={[0,2,5,10]}/>
          </div>}
          <div className="limit">
            <label className="switch"><input type="checkbox" checked={guard} onChange={e=>setGuard(e.target.checked)}/><span/>Safety limit</label>
            <small>Only fund placements that meet this rule.</small>
          </div>
          {guard && <>
            <div className="rules">
              <label className="field">Metric
                <select aria-label="Metric" value={custom?"custom":metric} onChange={e=>{
                  const v=e.target.value;setCustom(v==="custom");setMetric(v==="custom"?"":v);
                  if(v!=="custom"){setOp(v==="Completion rate"?">=":"<=");setPct(v==="Completion rate"?"95":"5");}
                }}>
                  {metrics.map(m=><option key={m}>{m}</option>)}<option value="custom">Custom metric…</option>
                </select>
              </label>
              <label className="field">Must stay
                <select aria-label="Must stay" value={op} onChange={e=>setOp(e.target.value)}><option value="<=">At or below</option><option value=">=">At or above</option></select>
              </label>
              <Amount percent label="Limit" value={pct} change={setPct} presets={op==="<="?[2,5,10]:[80,90,95]}/>
            </div>
            {custom && <label className="field">Custom metric name<input value={metric} placeholder="e.g. Cancellation rate" onChange={e=>setMetric(e.target.value)}/></label>}
            {metric==="Completion rate" && <p className="small">Use completed events in guardrail_bad and total attempts in guardrail_total.</p>}
            {valid && rows.some((x:any)=>x.guardrail_total==null||x.guardrail_total===0) && <div className="flag warn">Placements without a reported rate can’t receive funding while this limit is on.</div>}
          </>}
        </Section>

        <Section num={3} title="Analysis mode">
          <div className="goals two">
            <button aria-pressed={!ai} onClick={()=>{setAI(false);setImage(null);setPlacement("");setErrors([]);}}><Icon name="lock"/><span>Local analysis</span><small>Use your data and rules on this device.</small></button>
            <button aria-pressed={ai} onClick={()=>setAI(true)}><Icon name="spark"/><span>Gemini strategy</span><small>Check campaign instructions and images.</small></button>
          </div>
          {ai && <div className="ai-options">
            <p>Running this analysis sends placement data, settings, your brief and any image to Google Gemini.</p>
            <h3>Build a brief <small>Optional</small></h3>
            <div className="chips">{briefOptions.map(t=>
              <button key={t} aria-pressed={brief.includes(t)} onClick={()=>setBrief(brief.includes(t)?brief.replace(t,"").trim():[brief.trim(),t].filter(Boolean).join(" "))}>{t}</button>
            )}</div>
            <textarea id="brief" aria-label="Campaign brief" rows={3} maxLength={6000} value={brief} onChange={e=>setBrief(e.target.value)} placeholder="Select instructions above or write your own."/>
            <label className="field">Creative image <small>Optional · PNG or JPEG up to 4 MB</small>
              <input type="file" accept="image/png,image/jpeg" onChange={e=>{
                const f=e.target.files?.[0];setImage(null);setPlacement("");setErrors([]);
                if(!f)return;
                if(f.size>4000000 || !["image/png","image/jpeg"].includes(f.type)){setErrors(["Choose a PNG or JPEG up to 4 MB."]);e.target.value="";return;}
                setImage(f);
              }}/>
            </label>
            {image && <label className="field">Which placement uses this image?
              <select id="creative-row" value={placement} onChange={e=>setPlacement(e.target.value)}>
                <option value="">Select a placement</option>
                {rows.map((row:any,i:number)=><option key={i} value={`row_${i+1}`}>{row.name} · {row.group}</option>)}
              </select>
            </label>}
          </div>}
        </Section>
      </fieldset>
      <aside>
        <div className="summary">
          <div className="summary-top">
            <div>Analysis summary</div>
            <strong>{budget && +budget>0?dollars.format(+budget):"—"}</strong>
            <span>Available budget</span>
          </div>
          <div className="summary-body">
            <dl>
              <div><dt>Placements</dt><dd>{valid?rows.length:"—"}</dd></div>
              {group && <div><dt>Funding group</dt><dd>{group}</dd></div>}
              <div><dt>Goal</dt><dd>{goalName}</dd></div>
              <div><dt>Safety limit</dt><dd>{guard?metric+" "+(op==="<="?"≤":"≥")+" "+pct+"%":"Off"}</dd></div>
              <div><dt>Mode</dt><dd>{ai?"Gemini strategy":"Local analysis"}</dd></div>
            </dl>
            <div role="status">
              {issue && <p className="mute small">{issue}</p>}
              {errors.map((e,i)=><p key={i} className="err">{e}</p>)}
            </div>
            <button className="primary run" disabled={!!issue||busy||loading} onClick={submit}>
              {busy?"Analyzing…":loading?"Loading…":"View results"}<Icon name="arrow"/>
            </button>
            {busy && <progress aria-label="Running analysis"/>}
            {!valid && !busy && !loading && <button className="text demo" onClick={()=>loadData()}>Try with sample data</button>}
          </div>
        </div>
        <div className="privacy"><Icon name={ai?"spark":"shield"}/>{ai?"Gemini will receive the data for this analysis.":"Your campaign data stays on this device."}</div>
      </aside>
    </div>
  </>;
}
