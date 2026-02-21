export const API_BASE = process.env.NEXT_PUBLIC_API_BASE || "http://127.0.0.1:8000";

export async function generate(prompt: string, max_attempts = 2, session_id?: string) {
  const res = await fetch(`${API_BASE}/generate`, {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify({ prompt, max_attempts, session_id })
  });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}

export async function edit(instruction: string, session_id: string, max_attempts = 2) {
  const res = await fetch(`${API_BASE}/edit`, {
    method: "POST",
    headers: {"Content-Type":"application/json"},
    body: JSON.stringify({ instruction, session_id, max_attempts })
  });
  if (!res.ok) throw new Error(await res.text());
  return res.json();
}