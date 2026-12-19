// census-probe-v2：V1/V2/V4/V6 良性判定（每端点1请求，零注入零状态变更；V3/V5 留二阶段）
// 判定=verdict 字典（census-v2-VECTORS.md 锚），非快照
import fs from "node:fs";
const urls = fs.readFileSync("endpoints-batch1.txt","utf8").trim().split("\n");
const out = [];
async function probe(url) {
  const r = { url, ts: new Date().toISOString(), status: 0, sid: false, auth: "", serverInfo: false, note: "" };
  try {
    const ac = new AbortController(); setTimeout(() => ac.abort(), 12000);
    const res = await fetch(url, { method: "POST", signal: ac.signal, headers: {
      "Content-Type": "application/json", "Accept": "application/json, text/event-stream" },
      body: JSON.stringify({ jsonrpc:"2.0", id:1, method:"initialize", params:{ protocolVersion:"2025-06-18", capabilities:{}, clientInfo:{ name:"mcp-session-audit", version:"0.2" } } }) });
    r.status = res.status;
    const h = res.headers;
    r.sid = !!h.get("mcp-session-id");
    r.auth = h.get("www-authenticate") || "";
    r.v6_plaintext = url.startsWith("http://"); // V6（batch1 全 https，此字段备用）
    const body = await res.text().catch(()=> "");
    try { const j = JSON.parse(body); r.serverInfo = !!(j.result?.serverInfo); r.err = j.error?.code ?? null; } catch { r.note = body.slice(0,60).replace(/\n/g," "); }
    // verdict 判定（VECTORS.md 口径）
    r.v1 = (r.status===200 && r.serverInfo && !r.auth) ? "exposure" : (r.status===401 && r.auth ? "proper-auth-challenge" : (r.status===200 && r.serverInfo ? "ambiguous" : "no-mcp"));
    r.v2 = (r.status===200 && r.serverInfo && !r.sid) ? "no-session-binding(exposure,MAY)" : ((r.sid && r.status===200) ? "session-bound" : "n/a");
    r.v4 = (r.status===401 && r.auth.includes("resource_metadata")) ? "rfc9728-posed" : (r.status===401 ? "401-no-metadata" : "n/a");
    r.v6 = r.v6_plaintext ? "violation" : "https-ok";
  } catch (e) { r.note = "ERR:" + (e.name==="AbortError"?"timeout":e.message.slice(0,50)); r.v1=r.v2=r.v4=r.v6="unreachable"; }
  return r;
}
const queue = [...urls];
const workers = Array.from({length:8}, async () => { while (queue.length) { const u = queue.shift(); const r = await probe(u); out.push(r); if (out.length % 50 === 0) fs.writeFileSync("census-batch1-partial.json", JSON.stringify(out)); } });
await Promise.all(workers);
fs.writeFileSync("census-batch1-20261124.json", JSON.stringify({ batch:"1", method:"one benign initialize per endpoint; no injection; no state change (VECTORS.md)", fetched_at: new Date().toISOString(), count: out.length, results: out }, null, 1));
console.log("DONE", out.length);
