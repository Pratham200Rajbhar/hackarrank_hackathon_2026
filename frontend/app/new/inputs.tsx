import { useState } from "react";
import { Icon } from "../icons";

export function Amount({label, value, change, presets, percent=false}: {
  label:string; value:string; change:(next:string)=>void; presets:number[]; percent?:boolean
}) {
  return <div className="field">
    <label>{label}
      <span className="amount">
        {!percent && <span>$</span>}
        <input aria-label={label} type="number" min={0} max={percent ? 100 : undefined} step={percent ? "any" : "0.01"} value={value} onChange={e=>change(e.target.value)}/>
        {percent && <span>%</span>}
      </span>
    </label>
    <div className="chips">{presets.map(n=><button key={n} aria-pressed={value!=="" && +value===n} onClick={()=>change(String(n))}>
      {percent ? n+"%" : "$"+n.toLocaleString("en-US")}
    </button>)}</div>
  </div>;
}

export function Section({num,title,children}:{num:number;title:string;children:React.ReactNode}) {
  return <section className="card step"><h2><span>{num}</span>{title}</h2>{children}</section>;
}

type Row = {name:string; group:string; spend:number; outcomes:number|null; eligible:boolean; max_spend:number|null};

export function Preview({rows}:{rows:Row[]}) {
  const [expanded,setExpanded] = useState(false);
  return <div className="preview">
    <table className="records"><thead><tr><th>Placement</th><th>Group</th><th>Spend</th><th>Outcomes</th><th>Cap</th></tr></thead>
      <tbody>{rows.slice(0, expanded ? rows.length : 3).map((x,i)=><tr key={i}>
        <td data-label="Placement">{x.name}{!x.eligible && <small> · Ineligible</small>}</td>
        <td data-label="Group">{x.group}</td><td data-label="Spend">${x.spend.toLocaleString("en-US")}</td>
        <td data-label="Outcomes">{x.outcomes ?? "Pending"}</td><td data-label="Cap">{x.max_spend==null?"—":"$"+x.max_spend}</td>
      </tr>)}</tbody>
    </table>
    {rows.length>3 && <button className="text" aria-expanded={expanded} onClick={()=>setExpanded(!expanded)}>{expanded?"Show fewer rows":"Show all "+rows.length+" rows"}</button>}
  </div>;
}

export function GoalPicker({goal,change}:{goal:string;change:(v:string)=>void}) {
  return <div className="goals" role="group" aria-label="Campaign goal">{goals.map(g=>
    <button key={g.id} aria-pressed={goal===g.id} onClick={()=>change(g.id)}>
      <Icon name={g.icon} size={21}/><span>{g.name}</span><small>{g.detail}</small>
    </button>)}</div>;
}

export const goals = [
  {id:"cost_per_outcome", name:"Lowest cost",detail:"Spend less per outcome",icon:"target"},
  {id:"max_outcomes", name:"Most outcomes",detail:"Get more results for your budget",icon:"layers"},
  {id:"net_value",name:"Highest net value",detail:"Maximize value after costs",icon:"trend"}
] as const;
