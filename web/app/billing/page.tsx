"use client";
import { useState } from "react";

const API = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

export default function BillingPage() {
  const [orgId, setOrgId] = useState("1");
  const [result, setResult] = useState("");

  async function checkout() {
    const token = localStorage.getItem("token") || "";
    const r = await fetch(`${API}/api/v1/billing/checkout`, {
      method: "POST",
      headers: {
        "Content-Type": "application/json",
        Authorization: `Bearer ${token}`,
      },
      body: JSON.stringify({ org_id: Number(orgId) }),
    });
    const data = await r.json();
    setResult(JSON.stringify(data, null, 2));
  }

  return (
    <section>
      <h1>Billing</h1>
      <p>Launch a stub Stripe Checkout session for an organization you own or admin.</p>
      <div className="panel">
        <label>Org ID</label>
        <input value={orgId} onChange={(e) => setOrgId(e.target.value)} />
        <button className="btn" onClick={checkout}>Create checkout session</button>
        <pre>{result}</pre>
      </div>
    </section>
  );
}
