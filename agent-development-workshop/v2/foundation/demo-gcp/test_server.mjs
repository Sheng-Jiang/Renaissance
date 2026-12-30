/**
 * Automated smoke test for the runnable GCP DemoHub (WOW-AF-201).
 * Starts createServer() on an ephemeral port and verifies all 6 demos + closed loop.
 */

import assert from "node:assert/strict";
import { createServer } from "./server.mjs";

const server = createServer();
await new Promise((resolve) => server.listen(0, "127.0.0.1", resolve));
const { port } = server.address();
const base = `http://127.0.0.1:${port}`;

async function jsonReq(path, opts = {}) {
  const res = await fetch(`${base}${path}`, {
    headers: { "Content-Type": "application/json", "X-User-Id": "smoke-test@wow-af-201" },
    ...opts,
  });
  return { status: res.status, data: await res.json() };
}

try {
  // Health & SCAR-5A fail-closed readiness probe
  const h = await jsonReq("/healthz");
  assert.equal(h.status, 200);
  const rOk = await jsonReq("/readyz");
  assert.equal(rOk.status, 200);
  const rFail = await jsonReq("/readyz?simulate_missing_table=1");
  assert.equal(rFail.status, 503);
  assert.equal(rFail.data.error, "MISSING_REQUIRED_TABLE");

  // Demo 1: RAG OFF (36) vs RAG ON (95) + EMPTY_RETRIEVAL guard (SCAR-2)
  const d1Off = await jsonReq("/api/demo1/rag", {
    method: "POST",
    body: JSON.stringify({ query: "中秋怀人", useRag: false }),
  });
  assert.equal(d1Off.data.groundedness, 36);
  const d1On = await jsonReq("/api/demo1/rag", {
    method: "POST",
    body: JSON.stringify({ query: "中秋怀人", useRag: true, useFewShot: true }),
  });
  assert.ok(d1On.data.groundedness >= 94);
  const d1Empty = await jsonReq("/api/demo1/rag", {
    method: "POST",
    body: JSON.stringify({ query: "中秋怀人", useRag: true, simulateEmpty: true }),
  });
  assert.equal(d1Empty.data.status, "EMPTY_RETRIEVAL");

  // Demo 2: ADK 3-tool ReAct trace + deterministic referee (SCAR-3)
  const d2 = await jsonReq("/api/demo2/agent", { method: "POST", body: JSON.stringify({}) });
  assert.equal(d2.data.tools.length, 3);
  assert.equal(d2.data.trace[1].observation.isValid, false);
  assert.equal(d2.data.trace[2].observation.isValid, true);

  // Demo 3: 5-request HTTP 202 burst + idempotency + DLQ
  const keys = ["t1", "t2", "t3", "t4", "t4"];
  const burst = await Promise.all(
    keys.map((k) => jsonReq("/api/demo3/submit", { method: "POST", body: JSON.stringify({ idempotency_key: k }) }))
  );
  assert.ok(burst.every((b) => b.status === 202));
  assert.equal(burst[4].data.deduplicated, true);
  await jsonReq("/api/demo3/submit", { method: "POST", body: JSON.stringify({ poison: true }) });
  await new Promise((r) => setTimeout(r, 240));
  const list = await jsonReq("/api/demo3/tasks");
  assert.ok(list.data.tasks.some((t) => t.status === "SUCCEEDED"));
  assert.ok(list.data.tasks.some((t) => t.status === "DLQ"));

  // Demo 4: Cold MISS vs Warm Redis L1 HIT (1.8ms / 76x) + Pre-Filter vs Post-Filter (SCAR-6)
  const d4Cold = await jsonReq("/api/demo4/query", {
    method: "POST",
    body: JSON.stringify({ query: "明月几时有", author: "苏轼" }),
  });
  assert.equal(d4Cold.data.latencyMs, 138);
  assert.equal(d4Cold.data.preFilter.count, 3);
  assert.ok(d4Cold.data.postFilter.count < d4Cold.data.preFilter.count);
  const d4Warm = await jsonReq("/api/demo4/query", {
    method: "POST",
    body: JSON.stringify({ query: "明月几时有", author: "苏轼" }),
  });
  assert.equal(d4Warm.data.latencyMs, 1.8);
  assert.equal(d4Warm.data.speedup, 76);

  // Demo 5A: Model Armor indirect injection block + benign photo + purge (SCAR-7B)
  const d5Block = await jsonReq("/api/demo5/vision-poem", {
    method: "POST",
    body: JSON.stringify({ photoId: "huanghelou", simulateInjection: true }),
  });
  assert.equal(d5Block.status, 400);
  assert.equal(d5Block.data.blocked, true);
  const d5Ok = await jsonReq("/api/demo5/vision-poem", {
    method: "POST",
    body: JSON.stringify({ photoId: "xihu" }),
  });
  assert.equal(d5Ok.status, 200);
  assert.equal(d5Ok.data.check.isValid, true);
  const purge = await jsonReq("/api/demo5/uploads", { method: "DELETE" });
  assert.equal(purge.data.purged, 1);

  // Demo 5B -> Demo 1 live closed loop!
  const d5Ocr = await jsonReq("/api/demo5/ocr-ingest", { method: "POST" });
  assert.equal(d5Ocr.status, 200);
  assert.equal(d5Ocr.data.qualityMetrics.length, 4);
  const d1Closed = await jsonReq("/api/demo1/rag", {
    method: "POST",
    body: JSON.stringify({ query: d5Ocr.data.closedLoopTestQuery, useRag: true }),
  });
  assert.ok(d1Closed.data.sources.some((s) => s.id === "ocr-sushi-midautumn-book"));

  // Demo 6: Zero-plaintext, OTel spans, 6-field audit & 2 Cloud Logging queries
  const d6 = await jsonReq("/api/demo6/observability");
  assert.equal(d6.data.secretAudit.plaintextKeyMatches, 0);
  assert.equal(d6.data.loggingQueries.length, 2);
  assert.ok(d6.data.spans.length >= 3);
  assert.ok(d6.data.auditLogs.length >= 1);

  console.log("DEMOHUB SMOKE TEST PASSED: healthz, readyz fail-closed, Demo 1-6 & live Demo 5B->1 closed loop OK.");
} finally {
  server.close();
}

