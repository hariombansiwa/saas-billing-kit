"use client";
import { useState } from "react";

const API = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";

export default function HomePage() {
  const [email, setEmail] = useState("owner@acme.test");
  const [password, setPassword] = useState("password123");
  const [name, setName] = useState("Alex Owner");
  const [org, setOrg] = useState("Acme Labs");
  const [token, setToken] = useState("");
  const [orgs, setOrgs] = useState<any[]>([]);
  const [error, setError] = useState("");

  async function signup() {
    setError("");
    const r = await fetch(`${API}/api/v1/auth/signup`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ email, password, name, org_name: org }),
    });
    const data = await r.json();
    if (!r.ok) return setError(data.detail || "signup failed");
    setToken(data.access_token);
    localStorage.setItem("token", data.access_token);
  }

  async function loadOrgs() {
    const t = token || localStorage.getItem("token") || "";
    const r = await fetch(`${API}/api/v1/auth/me/orgs`, {
      headers: { Authorization: `Bearer ${t}` },
    });
    const data = await r.json();
    if (!r.ok) return setError(data.detail || "failed");
    setOrgs(data);
  }

  return (
    <section>
      <h1>Ship multi-tenant SaaS without reinventing billing.</h1>
      <p>
        Create an organization, assign RBAC roles, and open Stripe checkout stubs from a single starter kit.
      </p>
      <div className="panel">
        <label>Email</label>
        <input value={email} onChange={(e) => setEmail(e.target.value)} />
        <label>Password</label>
        <input type="password" value={password} onChange={(e) => setPassword(e.target.value)} />
        <label>Name</label>
        <input value={name} onChange={(e) => setName(e.target.value)} />
        <label>Organization</label>
        <input value={org} onChange={(e) => setOrg(e.target.value)} />
        <button className="btn" onClick={signup}>Create account</button>
        <button className="btn" style={{ marginLeft: 8, background: "#244" }} onClick={loadOrgs}>
          Load orgs
        </button>
        {error && <p>{error}</p>}
        {token && <p>Token acquired.</p>}
        {orgs.map((o) => (
          <p key={o.id}>{o.name} · {o.plan} · {o.role}</p>
        ))}
      </div>
    </section>
  );
}
