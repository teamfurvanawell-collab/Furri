
import React, { useRef, useState } from "react";

type Card = { kind: string; content: string; level?: string; action?: { label: string; maps_query: string } };

export default function ChatWidget({ apiBase }: { apiBase: string }) {
  const [messages, setMessages] = useState<{ role: "user"|"assistant"; content: string }[]>([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const sessionId = useRef(Math.random().toString(36).slice(2));

  async function send(msg: string) {
    if(!msg.trim()) return;
    setLoading(true);
    setMessages(m => [...m, { role: "user", content: msg }]);
    const res = await fetch(`${apiBase}/chat`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ session_id: sessionId.current, message: msg })
    });
    const data = await res.json();
    const text = (data.cards || []).map((c: Card) => {
      if (c.kind === "alert" && c.level === "danger") {
        return `🚨 ${c.content}\n\n[${c.action?.label}](https://www.google.com/maps/search/${encodeURIComponent(c.action!.maps_query)})`;
      }
      if (c.kind === "alert" && c.level === "warning") return `⚠️ ${c.content}`;
      return c.content;
    }).join("\n\n");
    setMessages(m => [...m, { role: "assistant", content: text }]);
    setLoading(false);
  }

  return (
    <div className="fw-card">
      <div className="fw-header">Furri</div>
      <div className="fw-body">
        {messages.map((m, i) => (
          <div key={i} className={`fw-msg ${m.role}`}>{m.content}</div>
        ))}
        {loading && <div className="fw-msg assistant">Typing…</div>}
      </div>
      <div className="fw-input">
        <input value={input} onChange={e => setInput(e.target.value)} placeholder="Ask Furri about any pet’s wellness…" onKeyDown={e=>{if(e.key==='Enter'){send(input);setInput('')}}} />
        <button onClick={()=>{send(input);setInput("")}} disabled={loading || !input.trim()}>Send</button>
      </div>
      <div className="fw-disclaimer">General guidance — not a substitute for a veterinarian.</div>
    </div>
  );
}
