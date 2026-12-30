/**
 * WOW-AF-201 Runnable Google Cloud DemoHub Server (Node >= 20, zero external npm dependencies).
 *
 * Mirrors Poetry / 声律华章's 6-panel DemoHub natively onto Google Cloud with a
 * Live / Mock dual-driver engine (auto-uses Gemini API when GEMINI_API_KEY is set).
 */

import crypto from "node:crypto";
import fs from "node:fs";
import http from "node:http";
import path from "node:path";
import { fileURLToPath } from "node:url";
import {
  CORPUS_STATS,
  clearCache,
  getCache,
  getCorpus,
  ingestDocument,
  searchCorpus,
  setCache,
} from "./lib/corpus.mjs";
import { callGeminiWithFreshTimeout, getDriverMode, screenWithModelArmor } from "./lib/gcpDriver.mjs";
import { detectPoemIntent, verifyPoemRhythm } from "./lib/rhythmReferee.mjs";

const __filename = fileURLToPath(import.meta.url);
const __dirname = path.dirname(__filename);
const PUBLIC_DIR = path.join(__dirname, "public");

const MIME_TYPES = {
  ".html": "text/html; charset=utf-8",
  ".css": "text/css; charset=utf-8",
  ".js": "application/javascript; charset=utf-8",
  ".json": "application/json; charset=utf-8",
  ".svg": "image/svg+xml",
  ".png": "image/png",
  ".jpg": "image/jpeg",
};

const FALLBACK_PHOTOS = [
  { id: "huanghelou", label: "黄鹤楼（建筑）", scene: "飞檐画栋，暮色长江，孤舟远去" },
  { id: "xihu", label: "西湖秋月（山水）", scene: "烟波平湖，银盘初上，远山如黛" },
  { id: "group", label: "课堂合影（合影）", scene: "灯火明亮，群贤毕至，共话诗心" },
];

const LOGGING_QUERIES = [
  {
    name: "Query 1 · Silent Empty Retrieval Detector (SCAR-2)",
    query: 'jsonPayload.event="rag_search" AND jsonPayload.retrieval_hit_count=0',
  },
  {
    name: "Query 2 · End-User Action & Safety Block Audit (SCAR-7B/7C)",
    query: 'jsonPayload.event="safety_block" OR jsonPayload.actor_user_id!=""',
  },
];

function readBody(req) {
  const MAX_BYTES = 5 * 1024 * 1024;
  return new Promise((resolve, reject) => {
    const chunks = [];
    let totalBytes = 0;
    let failed = false;
    req.on("data", (chunk) => {
      if (failed) return;
      const buf = Buffer.isBuffer(chunk) ? chunk : Buffer.from(chunk);
      totalBytes += buf.length;
      if (totalBytes > MAX_BYTES) {
        failed = true;
        req.destroy();
        reject(new Error("Payload too large"));
        return;
      }
      chunks.push(buf);
    });
    req.on("end", () => {
      if (!failed) resolve(Buffer.concat(chunks).toString("utf8"));
    });
    req.on("error", (err) => {
      if (!failed) reject(err);
    });
  });
}

function sendJson(res, status, payload) {
  res.writeHead(status, {
    "Content-Type": "application/json; charset=utf-8",
    "Access-Control-Allow-Origin": "*",
    "Access-Control-Allow-Headers": "Content-Type, X-User-Id, X-Tenant-Id, X-Demo-Token, Authorization",
    "Access-Control-Allow-Methods": "GET, POST, DELETE, OPTIONS",
  });
  res.end(JSON.stringify(payload));
}

function serveStatic(pathname, res) {
  let safe = path.normalize(pathname).replace(/^(\.\.[/\\])+/, "");
  if (safe === "/" || safe === "") safe = "/index.html";
  let filePath = path.join(PUBLIC_DIR, safe);
  if (!fs.existsSync(filePath) || fs.statSync(filePath).isDirectory()) {
    filePath = path.join(PUBLIC_DIR, "index.html");
  }
  if (!fs.existsSync(filePath)) {
    res.writeHead(404, { "Content-Type": "text/plain; charset=utf-8" });
    res.end("Not Found");
    return;
  }
  const ext = path.extname(filePath).toLowerCase();
  res.writeHead(200, { "Content-Type": MIME_TYPES[ext] || "application/octet-stream" });
  fs.createReadStream(filePath).pipe(res);
}

export function createServer() {
  const tasks = new Map();
  const idempotencyMap = new Map(); // key: `${tenantId}:${idempotency_key}` -> { taskId, expiresAt }
  const liveRateBuckets = new Map(); // key: tenantId -> timestamps[]
  const uploads = [];
  const auditLogs = [];
  const IDEMPOTENCY_TTL_MS = 60 * 60 * 1000;
  let lastSpans = [
    { name: "http.ingress", startMs: 0, durationMs: 4210, status: "OK" },
    { name: "redis.l1.get", startMs: 4, durationMs: 2, status: "MISS" },
    { name: "pgvector.l2.search", startMs: 7, durationMs: 31, status: "HIT (pre-filtered)" },
    { name: "gemini.generate", startMs: 40, durationMs: 3820, status: "OK (TTFT: 640ms)" },
    { name: "tool.verify_poem_rhythm", startMs: 3862, durationMs: 4, status: "PASS" },
    { name: "response.stream_end", startMs: 3868, durationMs: 342, status: "OK" },
  ];

  function checkLiveRateLimit(tenantId) {
    const maxPerMin = Math.max(1, Number(process.env.MAX_LIVE_CALLS_PER_MIN) || 10);
    const cutoff = Date.now() - 60_000;
    const recent = (liveRateBuckets.get(tenantId) || []).filter((ts) => ts > cutoff);
    if (recent.length >= maxPerMin) return false;
    recent.push(Date.now());
    liveRateBuckets.set(tenantId, recent);
    return true;
  }

  function recordAudit({ actorUserId, tenantId, event, retrievalHitCount = null, toolName = null, sideEffect = null }) {
    auditLogs.unshift({
      who_actor_user_id: actorUserId || "demo-instructor@wow-af-201",
      tenant_id: tenantId || "tenant-classroom",
      when_started_at: new Date().toISOString(),
      when_finished_at: new Date().toISOString(),
      event,
      retrieval_hit_count: retrievalHitCount,
      tool_name: toolName,
      side_effect: sideEffect,
    });
    if (auditLogs.length > 25) auditLogs.pop();
  }

  function processTaskAsync(taskId, poison) {
    const task = tasks.get(taskId);
    if (!task) return;
    setTimeout(() => {
      task.status = "PROCESSING";
      task.attempts += 1;
      setTimeout(() => {
        if (poison) {
          task.status = "DLQ";
          task.error = "POISON_PAYLOAD: max retries exhausted -> routed to Dead-Letter Topic";
        } else {
          task.status = "SUCCEEDED";
          task.result = verifyPoemRhythm("床前明月光\n疑是地上霜\n举头望明月\n低头思故乡", { checkContrast: false });
        }
        task.updatedAt = new Date().toISOString();
      }, 90);
    }, 60);
  }

  return http.createServer(async (req, res) => {
    const url = new URL(req.url || "/", `http://${req.headers.host || "localhost"}`);
    const pathname = url.pathname;
    const method = (req.method || "GET").toUpperCase();
    const actorUserId = req.headers["x-user-id"] || "student-01@wow-af-201";
    const tenantId = req.headers["x-tenant-id"] || "tenant-classroom";

    if (method === "OPTIONS") {
      res.writeHead(204, {
        "Access-Control-Allow-Origin": "*",
        "Access-Control-Allow-Methods": "GET, POST, DELETE, OPTIONS",
        "Access-Control-Allow-Headers": "Content-Type, X-User-Id, X-Tenant-Id, X-Demo-Token, Authorization",
      });
      res.end();
      return;
    }

    // Optional token guard for live Cloud Run deployments with GEMINI_API_KEY
    const requiredToken = process.env.DEMO_ACCESS_TOKEN;
    if (requiredToken && pathname.startsWith("/api/")) {
      const authHeader = String(req.headers.authorization || "");
      const provided =
        req.headers["x-demo-token"] ||
        (authHeader.startsWith("Bearer ") ? authHeader.slice(7).trim() : "");
      if (provided !== requiredToken) {
        return sendJson(res, 401, { error: "UNAUTHORIZED", message: "Valid X-Demo-Token or Bearer token required." });
      }
    }

    try {
      if (pathname === "/healthz" && method === "GET") {
        return sendJson(res, 200, { status: "ok", ...getDriverMode() });
      }
      if (pathname === "/readyz" && method === "GET") {
        // SCAR-5A: fail closed if required security/audit/rate-limit tables are missing
        if (url.searchParams.get("simulate_missing_table") === "1") {
          return sendJson(res, 503, {
            status: "not_ready",
            error: "MISSING_REQUIRED_TABLE",
            missing: ["rate_limits", "audit_logs"],
            note: "SCAR-5A: Fail closed instead of silently returning allow in catch block.",
          });
        }
        return sendJson(res, 200, { status: "ready", tablesChecked: ["rate_limits", "audit_logs", "poem_lines"] });
      }
      if (pathname === "/api/status" && method === "GET") {
        return sendJson(res, 200, {
          ...getDriverMode(),
          corpusCount: getCorpus().length,
          corpusStats: CORPUS_STATS,
          fallbackPhotos: FALLBACK_PHOTOS,
          activeUploads: uploads.length,
        });
      }

      // DEMO 1: RAG On/Off Toggle & Empty-Retrieval Guard (SCAR-2)
      if (pathname === "/api/demo1/rag" && method === "POST") {
        const body = JSON.parse((await readBody(req)) || "{}");
        const query = body.query || "中秋怀人，皓月当空";
        const useRag = body.useRag !== false;
        const useFewShot = body.useFewShot !== false;
        const dynasty = body.simulateEmpty ? "nonexistent" : body.dynasty || "";
        const badFailOpen = Boolean(body.badFailOpen);

        const hits = useRag ? searchCorpus({ query, dynasty, filterMode: "pre", limit: 3 }) : [];
        recordAudit({
          actorUserId,
          tenantId,
          event: "rag_search",
          retrievalHitCount: hits.length,
          toolName: "agent_search",
        });

        if (useRag && hits.length === 0 && !badFailOpen) {
          return sendJson(res, 200, {
            mode: getDriverMode().mode,
            status: "EMPTY_RETRIEVAL",
            groundedness: 0,
            metricCompliance: 0,
            retrievalHitCount: 0,
            sources: [],
            answer: "未检索到符合条件的已核实语料（EMPTY_RETRIEVAL）。已阻断静默降级，避免模型无依据编造。",
            warning: "SCAR-2 已拦截：0 条命中被当作一等错误状态处理并写入日志。",
          });
        }

        let answer = "今夜月色皎洁，令人想起远方亲友，愿大家岁岁平安团圆。（无真实典故支撑，典型空泛生成）";
        let groundedness = 36;
        let metricCompliance = 72;
        let mode = getDriverMode().mode;
        let status = "OK";
        let warning = null;

        if (useRag && hits.length > 0) {
          const refs = hits.map((h) => `《${h.title}》（${h.author}）`).join("、");
          answer = `已命中 ${refs}。结合典故响应：「${hits[0].content}」`;
          if (useFewShot) {
            groundedness = 95;
            metricCompliance = 100;
          } else {
            groundedness = 86;
            metricCompliance = 90;
          }
          if (getDriverMode().live && !checkLiveRateLimit(tenantId)) {
            return sendJson(res, 429, { error: "RATE_LIMITED", message: "Live Gemini rate limit exceeded for tenant." });
          }
          const live = await callGeminiWithFreshTimeout(
            `基于以下材料回答：${hits.map((h) => h.content).join("；")}\n问题：${query}`
          );
          if (live.live) {
            if (live.text) {
              answer = live.text;
            } else {
              status = "LIVE_DEGRADED";
              mode = "LIVE · DEGRADED (FALLBACK)";
              warning = `Live Gemini call failed (${live.error || "empty response"}) — explicitly degraded to sandbox fallback.`;
              recordAudit({ actorUserId, tenantId, event: "live_gemini_degraded", retrievalHitCount: hits.length, toolName: "gemini" });
            }
          }
        } else if (useRag && hits.length === 0 && badFailOpen) {
          groundedness = 22;
          status = "SILENT_FAIL_OPEN";
          answer = "（Bad Fail-Open 模式）检索返回 0 条但未报错，模型直接编造了不存在的宋代词句！";
        }

        lastSpans = [
          { name: "http.ingress", startMs: 0, durationMs: 245, status: "OK" },
          { name: "agent_search.retrieve", startMs: 5, durationMs: useRag ? 34 : 0, status: useRag ? `HIT(${hits.length})` : "BYPASS" },
          { name: "gemini.generate", startMs: 42, durationMs: 196, status },
        ];

        return sendJson(res, 200, {
          mode,
          status,
          useRag,
          useFewShot,
          retrievalHitCount: hits.length,
          groundedness,
          metricCompliance,
          sources: hits,
          answer,
          ...(warning ? { warning } : {}),
        });
      }

      // DEMO 2: ADK 3-Tool Agent & Deterministic Referee Loop (SCAR-3)
      if (pathname === "/api/demo2/agent" && method === "POST") {
        const body = JSON.parse((await readBody(req)) || "{}");
        const query = body.query || "以苏轼中秋意象作七言绝句并检查云健康状态";
        const intent = detectPoemIntent(query);
        const searchHits = searchCorpus({ query: "中秋 明月 苏轼", author: "苏轼", limit: 1 });
        const draft1 = "明月几时照玉台，把酒问明月空回。不知天上今何夕，万里清光入杯来。";
        const check1 = verifyPoemRhythm(draft1, { checkContrast: false });
        const draft2 = "床前明月光，疑是地上霜。举头望明月，低头思故乡。";
        const check2 = verifyPoemRhythm(draft2, { checkContrast: false });
        const health = {
          cloudRun: "healthy",
          cloudTasksQueueDepth: [...tasks.values()].filter((t) => t.status === "QUEUED").length,
          memorystoreRedis: "healthy",
          cloudSqlPgvector: "healthy",
        };
        recordAudit({ actorUserId, tenantId, event: "adk_agent_run", retrievalHitCount: searchHits.length, toolName: "verify_poem_rhythm" });

        return sendJson(res, 200, {
          mode: getDriverMode().mode,
          intent,
          maxRounds: 3,
          tools: [
            { name: "search_ancient_poetry", schema: "{ query: string, author?: string }" },
            { name: "verify_poem_rhythm", schema: "{ poemText: string } -> { isValid, score, errors[] }" },
            { name: "get_system_health", schema: "() -> { cloudRun, cloudTasksQueueDepth, memorystoreRedis, cloudSqlPgvector }" },
          ],
          trace: [
            { step: 1, thought: "需要苏轼中秋典故，调用 search_ancient_poetry。", action: "search_ancient_poetry('中秋 明月 苏轼')", observation: searchHits[0]?.title || "无命中" },
            { step: 2, thought: "生成第 1 轮草稿后调用确定性裁判 verify_poem_rhythm。", action: "verify_poem_rhythm(draft1)", observation: check1 },
            { step: 3, thought: "裁判返回结构化违规（孤平/落韵），执行第 2 轮修正并重验。", action: "verify_poem_rhythm(draft2)", observation: check2 },
            { step: 4, thought: "格律通过，调用运维工具汇报云端健康状态。", action: "get_system_health()", observation: health },
          ],
          finalAnswer: { poem: draft2, check: check2, health },
        });
      }

      // DEMO 3: Cloud Run + Cloud Tasks HTTP 202 Async Spike & DLQ (SCAR-4 / SCAR-5)
      if (pathname === "/api/demo3/submit" && method === "POST") {
        const body = JSON.parse((await readBody(req)) || "{}");
        const key = body.idempotency_key || "";
        const poison = Boolean(body.poison);
        const scopedKey = key ? `${tenantId}:${key}` : "";
        const now = Date.now();
        if (scopedKey && idempotencyMap.has(scopedKey)) {
          const entry = idempotencyMap.get(scopedKey);
          if (entry.expiresAt > now && tasks.has(entry.taskId)) {
            return sendJson(res, 202, { taskId: entry.taskId, deduplicated: true, task: tasks.get(entry.taskId) });
          }
          idempotencyMap.delete(scopedKey);
        }
        const taskId = `job-${crypto.randomBytes(4).toString("hex")}`;
        const task = {
          id: taskId,
          tenantId,
          prompt: body.prompt || "生成一首咏月诗",
          status: "QUEUED",
          attempts: 0,
          poison,
          createdAt: new Date().toISOString(),
          updatedAt: new Date().toISOString(),
        };
        tasks.set(taskId, task);
        if (scopedKey) idempotencyMap.set(scopedKey, { taskId, expiresAt: now + IDEMPOTENCY_TTL_MS });
        processTaskAsync(taskId, poison);
        return sendJson(res, 202, { taskId, deduplicated: false, task });
      }
      if (pathname === "/api/demo3/tasks" && method === "GET") {
        const scoped = [...tasks.values()].filter((t) => t.tenantId === tenantId);
        return sendJson(res, 200, { tasks: scoped.slice(-20) });
      }
      if (pathname === "/api/demo3/replay-dlq" && method === "POST") {
        let replayed = 0;
        for (const t of tasks.values()) {
          if (t.tenantId === tenantId && t.status === "DLQ") {
            t.poison = false;
            t.status = "QUEUED";
            processTaskAsync(t.id, false);
            replayed += 1;
          }
        }
        return sendJson(res, 200, { replayed });
      }

      // DEMO 4: 3-Tier Cache Benchmark & Pre-Filter vs Post-Filter (SCAR-6)
      if (pathname === "/api/demo4/query" && method === "POST") {
        const body = JSON.parse((await readBody(req)) || "{}");
        const query = body.query || "明月几时有";
        const author = body.author || "苏轼";
        const useCache = body.useCache !== false;
        const cacheKey = `v2:${tenantId}:${author}:${query}`;

        if (body.flushCache) clearCache();

        const preHits = searchCorpus({ query, author, filterMode: "pre", limit: 3 });
        const postHits = searchCorpus({ query, author, filterMode: "post", limit: 3 });

        const cached = useCache ? getCache(cacheKey) : null;
        let tier = "L3_FIRESTORE_AND_L2_PGVECTOR_MISS";
        let latencyMs = 138;
        let speedup = 1;
        let returnedPreItems = preHits;

        if (cached) {
          tier = "L1_MEMORYSTORE_REDIS_HIT";
          latencyMs = 1.8;
          speedup = 76;
          returnedPreItems = cached.value;
        } else {
          if (body.warmL2) {
            tier = "L2_CLOUD_SQL_PGVECTOR_HIT";
            latencyMs = 28;
            speedup = 5;
          }
          if (useCache) setCache(cacheKey, preHits);
        }

        return sendJson(res, 200, {
          mode: getDriverMode().mode,
          query,
          author,
          tier,
          latencyMs,
          speedup,
          cacheKey,
          corpusStats: CORPUS_STATS,
          preFilter: {
            count: returnedPreItems.length,
            recallPct: returnedPreItems.length > 0 ? 100 : 0,
            items: returnedPreItems,
          },
          postFilter: {
            count: postHits.length,
            recallPct: returnedPreItems.length > 0 ? Math.round((postHits.length / returnedPreItems.length) * 100) : 0,
            items: postHits,
          },
        });
      }

      // DEMO 5A: Multimodal Photo-to-Poem + Model Armor Indirect Injection Defense (SCAR-7B)
      if (pathname === "/api/demo5/vision-poem" && method === "POST") {
        const body = JSON.parse((await readBody(req)) || "{}");
        const fallback = FALLBACK_PHOTOS.find((p) => p.id === body.photoId) || FALLBACK_PHOTOS[0];
        const caption = body.caption || fallback.scene;
        const guard = screenWithModelArmor(caption, Boolean(body.simulateInjection));
        if (!guard.allowed) {
          recordAudit({ actorUserId, tenantId, event: "safety_block", toolName: "model_armor", sideEffect: "upload_rejected" });
          return sendJson(res, 400, { blocked: true, guard });
        }
        const poem = "床前明月光，疑是地上霜。举头望明月，低头思故乡。";
        const check = verifyPoemRhythm(poem, { checkContrast: false });
        uploads.push({ id: `up-${Date.now()}`, scene: caption, createdAt: new Date().toISOString() });
        return sendJson(res, 200, {
          blocked: false,
          guard,
          scene: caption,
          disclosure: "上传文件仅存于内存临时区，课后统一清空。",
          poem,
          check,
          activeUploads: uploads.length,
        });
      }
      if (pathname === "/api/demo5/uploads" && method === "DELETE") {
        const purged = uploads.length;
        uploads.length = 0;
        return sendJson(res, 200, { purged, activeUploads: 0 });
      }

      // DEMO 5B: Vertical Ancient-Book OCR 4-Metric Gate -> Closed-Loop Index Ingest (SCAR-7A)
      if (pathname === "/api/demo5/ocr-ingest" && method === "POST") {
        const extracted = {
          id: "ocr-sushi-midautumn-book",
          title: "水调歌头（古籍影印本）",
          author: "苏轼",
          dynasty: "宋",
          form: "词",
          content: "苏轼在中秋之夜写下：但愿人长久，千里共婵娟。（来源：古籍书影第 12 页，OCR 已校验入库）",
          tags: ["中秋", "苏轼", "长久", "愿望", "古籍", "明月", "之夜"],
          source: "ancient-book-scan/page-12 (DEMO-5B)",
          baseRank: 5,
          embeddingHint: 0.99,
        };
        const ingestResult = ingestDocument(extracted);
        recordAudit({ actorUserId, tenantId, event: "ocr_ingest", toolName: "document_ai", sideEffect: `indexed:${extracted.id}` });
        return sendJson(res, 200, {
          naiveHorizontalOcrError: "竖排繁体被横向拼接，栏线与印章混入正文，末尾「婵娟」被静默截断。",
          qualityMetrics: [
            { name: "准确率 (Accuracy)", value: "96.4%", threshold: "高代价人工全审 / 中等抽样标黄" },
            { name: "完整率 (Completeness)", value: "98.0%", threshold: "防遗漏（漏比错更危险）" },
            { name: "截断 (Truncation)", value: "0 条截断", threshold: "边界框与字符比例告警" },
            { name: "冲突 (Conflict)", value: "1 处异体字已标注", threshold: "记录选择依据待人工确认" },
          ],
          extracted,
          ingestResult,
          closedLoopTestQuery: "苏轼在中秋之夜写过哪首表达人长久愿望的词？",
        });
      }

      // DEMO 6: Zero-Plaintext Secrets, 6-Field Audit Log & OpenTelemetry Waterfall (SCAR-7C)
      if (pathname === "/api/demo6/observability" && method === "GET") {
        const tenantLogs = auditLogs.filter((l) => l.tenant_id === tenantId);
        return sendJson(res, 200, {
          mode: getDriverMode().mode,
          secretAudit: {
            plaintextKeyMatches: 0,
            command: 'grep -rn "AIza\\|GEMINI_API_KEY=" public/ lib/ server.mjs',
            authTier: "Workload Identity + Secret Manager (runtime resolution)",
          },
          badAuditExample: { actor: "backend-sa@project.iam.gserviceaccount.com", note: "无法追责具体用户" },
          auditLogs: tenantLogs,
          spans: lastSpans,
          loggingQueries: LOGGING_QUERIES,
        });
      }

      if (pathname.startsWith("/api/")) {
        return sendJson(res, 404, { error: "API route not found" });
      }
      return serveStatic(pathname, res);
    } catch (err) {
      return sendJson(res, 500, { error: String(err?.message || err) });
    }
  });
}

if (process.argv[1] && path.resolve(process.argv[1]) === __filename) {
  const port = Number(process.env.PORT) || 8080;
  const server = createServer();
  server.listen(port, () => {
    const mode = getDriverMode();
    console.log(`WOW-AF-201 GCP DemoHub running at http://localhost:${port} [${mode.mode}]`);
  });
}

