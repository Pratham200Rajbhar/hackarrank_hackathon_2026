import "./globals.css";
import Link from "next/link";
export const metadata = { title: "Budget Agent" };
export default function Root({ children }: { children: React.ReactNode }) {
  return (<html lang="en"><body><div className="wrap">
    <div className="bar"><Link href="/"><b>Budget Agent</b></Link><span className="grow" /><Link href="/new">New analysis</Link></div>{children}</div></body></html>);
}
