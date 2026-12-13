import "./globals.css";
import Link from "next/link";
export const metadata = { title: "Campaign Budget Agent" };
export default function Root({ children }: { children: React.ReactNode }) {
  return (<html lang="en"><body><div className="wrap">
    <div className="bar"><Link href="/"><b>Campaign Budget Agent</b></Link><span className="grow" />
      <a href="/api/decisions.csv">Export decisions</a></div>{children}</div></body></html>);
}
