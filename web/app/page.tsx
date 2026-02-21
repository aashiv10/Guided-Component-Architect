"use client";

import { useEffect, useState } from "react";
import { generate, edit } from "../lib/api";
import { embedAngularPreview } from "../lib/stackblitz";

export default function Page() {
  const [prompt, setPrompt] = useState("A login card with glassmorphism effect and a primary button");
  const [instruction, setInstruction] = useState("Now make the button fully rounded and add remember me checkbox");
  const [sessionId, setSessionId] = useState<string | null>(null);
  const [code, setCode] = useState<string>("");
  const [status, setStatus] = useState<string>("");

  async function onGenerate() {
    setStatus("Generating...");
    const res = await generate(prompt, 2, sessionId || undefined);
    setSessionId(res.session_id);
    setCode(res.component_code);
    setStatus(`Generated (valid=${res.valid}, attempts=${res.attempts})`);
  }

  async function onEdit() {
    if (!sessionId) return setStatus("Generate first to get session_id");
    setStatus("Editing...");
    const res = await edit(instruction, sessionId, 2);
    setCode(res.component_code);
    setStatus(`Edited (valid=${res.valid}, attempts=${res.attempts})`);
  }

  async function onPreview() {
    if (!code) return setStatus("Generate code first");
    setStatus("Launching preview...");
    await embedAngularPreview(code, "preview");
    setStatus("Preview loaded");
  }

  return (
    <div style={{ padding: 20, display: "grid", gap: 12 }}>
      <h1>Guided Component Architect — Live Preview</h1>
      <div style={{ display: "grid", gap: 8 }}>
        <label>Prompt</label>
        <textarea value={prompt} onChange={(e) => setPrompt(e.target.value)} rows={3} />
        <button onClick={onGenerate}>Generate</button>
      </div>

      <div style={{ display: "grid", gap: 8 }}>
        <label>Follow-up Edit (multi-turn)</label>
        <textarea value={instruction} onChange={(e) => setInstruction(e.target.value)} rows={2} />
        <button onClick={onEdit}>Apply Edit</button>
      </div>

      <div style={{ display: "flex", gap: 10, alignItems: "center" }}>
        <button onClick={onPreview}>Live Preview</button>
        <div><b>Status:</b> {status}</div>
        {sessionId && <div><b>session_id:</b> {sessionId}</div>}
      </div>

      <div style={{ display: "grid", gap: 8 }}>
        <label>Generated Code</label>
        <textarea value={code} readOnly rows={14} />
      </div>

      <div id="preview" style={{ height: 520, border: "1px solid #ddd", borderRadius: 8 }} />
    </div>
  );
}