import type { ReactNode } from "react";
import "./globals.css";

export const metadata = {
  title: "SaaS Billing Kit",
  description: "Multi-tenant SaaS starter with billing stubs",
};

export default function RootLayout({ children }: { children: ReactNode }) {
  return (
    <html lang="en">
      <body>
        <header className="top">
          <div className="brand">SaaS Billing Kit</div>
          <nav>
            <a href="/">Overview</a>
            <a href="/billing">Billing</a>
          </nav>
        </header>
        <main>{children}</main>
      </body>
    </html>
  );
}
