const paths = {
  upload: "M12 16V3m-5 5 5-5 5 5M4 14v5a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-5",
  download: "M12 3v13m-5-5 5 5 5-5M4 16v3a2 2 0 0 0 2 2h12a2 2 0 0 0 2-2v-3",
  sheet: "M14 2H5v20h14V7l-5-5v5h5M8 11h8m-8 4h8m-8 4h8m-4-8v8",
  edit: "m15 5 4 4M4 20l5-1L21 7l-4-4L5 15l-1 5Z",
  target: "M21 12a9 9 0 1 1-18 0 9 9 0 0 1 18 0ZM17 12a5 5 0 1 1-10 0 5 5 0 0 1 10 0ZM12 12h.1",
  trend: "M3 18 10 11l4 4 7-9m-6 0h6v6",
  layers: "M12 3 2 8l10 5 10-5-10-5ZM2 12l10 5 10-5M2 16l10 5 10-5",
  check: "m4 12 5 5L20 6",
  lock: "M5 10h14v11H5zM8 10V7a4 4 0 0 1 8 0v3m-4 4v3",
  spark: "m10 4 2.5 7L19 13l-6.5 2L10 22l-2.5-7L1 13l6.5-2L10 4Zm9-3v6m-3-3h6",
  arrow: "M3 12h17m-7-7 7 7-7 7",
  plus: "M5 12h14m-7-7v14",
  history: "M3 11a9 9 0 1 1 2 7M3 5v6h6m3-4v5l3 2",
  shield: "M12 2 4 5v6q0 7 8 11 8-4 8-11V5l-8-3Zm-4 10 3 3 5-6",
  close: "M6 6l12 12M6 18 18 6",
};
export function Icon({name, size = 17}: {name: keyof typeof paths; size?:number}) {
  return <svg aria-hidden="true" width={size} height={size} viewBox="0 0 24 24" fill="none" stroke="currentColor" strokeWidth="1.8" strokeLinecap="round" strokeLinejoin="round"><path d={paths[name]}/></svg>;
}
