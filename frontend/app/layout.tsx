import "./globals.css";
import Link from "next/link";
import { Icon } from "./icons";

export const metadata = { title: "Budget Agent" };

export default function Root({ children }: { children: React.ReactNode }) {
  return <html lang="en"><body>
    <header><nav className="wrap">
      <Link href="/" className="brand"><span className="logo"><i/><i/><i/></span>Budget Agent</Link>
      <Link href="/" className="history"><Icon name="history"/>History</Link>
      <Link href="/new" className="primary"><Icon name="plus"/>New analysis</Link>
    </nav></header>
    <main className="wrap">{children}</main>
  </body></html>;
}
