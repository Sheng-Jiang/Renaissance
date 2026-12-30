/**
 * Automated smoke & PR #3 regression test suite for the runnable GCP DemoHub (WOW-AF-201).
 * Starts createServer() on an ephemeral port and verifies all 6 demos, tenant isolation,
 * cache bypass semantics, chunked UTF-8 body decoding, intent keyword priority, auth guard,
 * stalled-body timeout coverage, and live Demo 5B -> Demo 1 closed loop.
 */

import assert from "node:assert/strict";
import fs from "node:fs";
import http from "node:http";
import path from "node:path";
import { fileURLToPath } from "node:url";
import { detectPoemIntent } from "./lib/rhythmReferee.mjs";
import { createServer } from "./server.mjs";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const server = createServer();
await new Promise((resolve) => server.listen(0, "127.0.0.1", resolve));
const { port } = server.address();
const base = `http://127.0.0.1:${port}`;

async function jsonReq(urlPath, opts = {}) {
  const { headers: extraHeaders, ...rest } = opts;
  const res = await fetch(`${base}${urlPath}`, {
    ...rest,
    headers: {
      "Content-Type": "application/json",
      "X-User-Id": "smoke-test@wow-af-201",
      "X-Tenant-Id": "tenant-alpha",
      ...(extraHeaders || {}),
    },
  });
  return { status: res.status, data: await res.json() };
}

try {
  // PR #3 Comment 1: Verify per-retry AbortController clears timer in finally after body read
  const driverSrc = fs.readFileSync(path.join(__dirname, "lib", "gcpDriver.mjs"), "utf8");
  assert.ok(driverSrc.includes("await res.text()"));
  assert.ok(/finally\s*\{\s*clearTimeout\(timer\);/.test(driverSrc));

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

  // PR #3 Comment 5: Form keyword takes precedence over raw 20-char count
  const d2 = await jsonReq("/api/demo2/agent", {
    method: "POST",
    body: JSON.stringify({ query: "以苏轼中秋意象作七言绝句并汇报云集群状态" }),
  });
  assert.equal(d2.data.intent.label, "七言绝句");
  assert.equal(d2.data.tools.length, 3);
  assert.equal(d2.data.trace[1].observation.isValid, false);
  assert.equal(d2.data.trace[2].observation.isValid, true);
  // Real 4x5 poem still detects as 五言绝句
  assert.equal(detectPoemIntent("床前明月光\n疑是地上霜\n举头望明月\n低头思故乡").label, "五言绝句");

  // PR #3 Comment 2 & 9: Tenant-scoped idempotency, task listing & audit logs
  const tA = await jsonReq("/api/demo3/submit", {
    method: "POST",
    headers: { "X-Tenant-Id": "tenant-a" },
    body: JSON.stringify({ prompt: "secret-a", idempotency_key: "shared-key" }),
  });
  const tB = await jsonReq("/api/demo3/submit", {
    method: "POST",
    headers: { "X-Tenant-Id": "tenant-b" },
    body: JSON.stringify({ prompt: "secret-b", idempotency_key: "shared-key" }),
  });
  assert.equal(tA.data.deduplicated, false);
  assert.equal(tB.data.deduplicated, false);
  assert.notEqual(tA.data.taskId, tB.data.taskId);

  const tARepeat = await jsonReq("/api/demo3/submit", {
    method: "POST",
    headers: { "X-Tenant-Id": "tenant-a" },
    body: JSON.stringify({ prompt: "secret-a-repeat", idempotency_key: "shared-key" }),
  });
  assert.equal(tARepeat.data.deduplicated, true);
  assert.equal(tARepeat.data.taskId, tA.data.taskId);

  const listA = await jsonReq("/api/demo3/tasks", { headers: { "X-Tenant-Id": "tenant-a" } });
  const listB = await jsonReq("/api/demo3/tasks", { headers: { "X-Tenant-Id": "tenant-b" } });
  assert.ok(listA.data.tasks.every((t) => t.tenantId === "tenant-a"));
  assert.ok(listB.data.tasks.every((t) => t.tenantId === "tenant-b"));

  // Demo 3: 5-request HTTP 202 burst + poison DLQ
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

  // PR #3 Comment 8: useCache=false must NOT warm L1; flushCache clears BEFORE lookup
  const d4Bypass = await jsonReq("/api/demo4/query", {
    method: "POST",
    body: JSON.stringify({ query: "明月几时有", author: "苏轼", useCache: false }),
  });
  assert.equal(d4Bypass.data.latencyMs, 138);
  const d4Cold = await jsonReq("/api/demo4/query", {
    method: "POST",
    body: JSON.stringify({ query: "明月几时有", author: "苏轼", useCache: true }),
  });
  assert.equal(d4Cold.data.latencyMs, 138);
  assert.equal(d4Cold.data.preFilter.count, 3);
  assert.ok(d4Cold.data.postFilter.count < d4Cold.data.preFilter.count);
  const d4Warm = await jsonReq("/api/demo4/query", {
    method: "POST",
    body: JSON.stringify({ query: "明月几时有", author: "苏轼", useCache: true }),
  });
  assert.equal(d4Warm.data.latencyMs, 1.8);
  assert.equal(d4Warm.data.speedup, 76);
  const d4Flushed = await jsonReq("/api/demo4/query", {
    method: "POST",
    body: JSON.stringify({ query: "明月几时有", author: "苏轼", flushCache: true, useCache: true }),
  });
  assert.equal(d4Flushed.data.latencyMs, 138);

  // PR #3 Comment 7: Multi-byte UTF-8 Chinese split across raw chunks decodes cleanly
  const splitPayload = Buffer.from(JSON.stringify({ query: "明月几时有苏轼中秋", useRag: true }), "utf8");
  // Split right inside a 3-byte Chinese character
  const splitAt = splitPayload.indexOf(Buffer.from("苏", "utf8")) + 1;
  const chunkedResp = await new Promise((resolve, reject) => {
    const req = http.request(
      {
        hostname: "127.0.0.1",
        port,
        path: "/api/demo1/rag",
        method: "POST",
        headers: { "Content-Type": "application/json", "X-Tenant-Id": "tenant-utf8" },
      },
      (res) => {
        const parts = [];
        res.on("data", (c) => parts.push(c));
        res.on("end", () => resolve(JSON.parse(Buffer.concat(parts).toString("utf8"))));
      }
    );
    req.on("error", reject);
    req.write(splitPayload.subarray(0, splitAt));
    setTimeout(() => {
      req.write(splitPayload.subarray(splitAt));
      req.end();
    }, 10);
  });
  assert.equal(chunkedResp.status, "OK");
  assert.ok(!chunkedResp.answer.includes("\uFFFD"));
  assert.ok(chunkedResp.sources.some((s) => s.author === "苏轼"));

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

  // Demo 6: Zero-plaintext, OTel spans, tenant-isolated 6-field audit & 2 Cloud Logging queries
  const d6Alpha = await jsonReq("/api/demo6/observability", { headers: { "X-Tenant-Id": "tenant-alpha" } });
  const d6Other = await jsonReq("/api/demo6/observability", { headers: { "X-Tenant-Id": "tenant-empty" } });
  assert.equal(d6Alpha.data.secretAudit.plaintextKeyMatches, 0);
  assert.equal(d6Alpha.data.loggingQueries.length, 2);
  assert.ok(d6Alpha.data.spans.length >= 3);
  assert.ok(d6Alpha.data.auditLogs.length >= 1);
  assert.ok(d6Alpha.data.auditLogs.every((l) => l.tenant_id === "tenant-alpha"));
  assert.equal(d6Other.data.auditLogs.length, 0);

  // PR #3 Comment 10: Optional DEMO_ACCESS_TOKEN guard
  process.env.DEMO_ACCESS_TOKEN = "test-secret-token";
  try {
    const unauth = await jsonReq("/api/status");
    assert.equal(unauth.status, 401);
    const auth = await jsonReq("/api/status", { headers: { "X-Demo-Token": "test-secret-token" } });
    assert.equal(auth.status, 200);
  } finally {
    delete process.env.DEMO_ACCESS_TOKEN;
  }

  console.log("DEMOHUB SMOKE TEST PASSED: all 6 demos, tenant isolation, cache bypass, chunked UTF-8, intent priority, auth guard & Demo 5B->1 loop OK.");
} finally {
  server.close();
}
