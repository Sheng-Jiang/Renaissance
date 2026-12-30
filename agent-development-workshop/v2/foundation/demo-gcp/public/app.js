const host = document.getElementById("panelHost");
const modeBadge = document.getElementById("modeBadge");
const modeText = document.getElementById("modeText");
let activeTab = "demo1";
let taskPollTimer = null;

function esc(str) {
  return String(str ?? "")
    .replaceAll("&", "&amp;")
    .replaceAll("<", "&lt;")
    .replaceAll(">", "&gt;");
}

async function api(path, opts = {}) {
  const res = await fetch(path, {
    headers: { "Content-Type": "application/json", "X-User-Id": "student-demo@wow-af-201" },
    ...opts,
  });
  return { status: res.status, data: await res.json() };
}

async function loadStatus() {
  const { data } = await api("/api/status");
  modeText.textContent = `${data.mode} · 语料 ${data.corpusCount} 演示条`;
  modeBadge.classList.toggle("live", Boolean(data.live));
}

function renderDemo1() {
  host.innerHTML = `
    <h2>Demo 1 · Workflow Builder + RAG 全流程（SCAR-2）</h2>
    <p class="panel-desc">切换 RAG 与 Few-shot 观察接地度变化（36 → 95），或触发空检索验证静默 Fail-Open 风险。</p>
    <div class="controls">
      <input id="d1Query" type="text" value="中秋怀人，皓月当空" />
      <label class="chk"><input id="d1Rag" type="checkbox" checked /> 开启 Agent Search (RAG)</label>
      <label class="chk"><input id="d1Few" type="checkbox" checked /> Few-shot</label>
      <label class="chk"><input id="d1Empty" type="checkbox" /> 模拟 0 命中</label>
      <label class="chk"><input id="d1Bad" type="checkbox" /> Bad Fail-Open</label>
      <button class="btn" id="d1Run">运行工作流</button>
    </div>
    <div id="d1Out" class="box">点击「运行工作流」查看检索节点、评分与引用。</div>
  `;
  document.getElementById("d1Run").onclick = async () => {
    const { data } = await api("/api/demo1/rag", {
      method: "POST",
      body: JSON.stringify({
        query: document.getElementById("d1Query").value,
        useRag: document.getElementById("d1Rag").checked,
        useFewShot: document.getElementById("d1Few").checked,
        simulateEmpty: document.getElementById("d1Empty").checked,
        badFailOpen: document.getElementById("d1Bad").checked,
      }),
    });
    const out = document.getElementById("d1Out");
    if (activeTab !== "demo1" || !out) return;
    const cls = data.groundedness >= 90 ? "ok" : data.status === "EMPTY_RETRIEVAL" ? "warn" : "bad";
    out.innerHTML = `
      <div class="kpi-row">
        <div class="kpi"><div class="label">状态</div><div class="val ${cls}">${esc(data.status)}</div></div>
        <div class="kpi"><div class="label">接地度</div><div class="val ${cls}">${data.groundedness}</div></div>
        <div class="kpi"><div class="label">格律合规率</div><div class="val">${data.metricCompliance}%</div></div>
        <div class="kpi"><div class="label">命中条数</div><div class="val">${data.retrievalHitCount}</div></div>
      </div>
      <p><strong>回答：</strong>${esc(data.answer)}</p>
      ${data.warning ? `<p style="color:var(--warn);margin-top:6px;">${esc(data.warning)}</p>` : ""}
      ${data.sources?.length ? `<pre class="code">${esc(JSON.stringify(data.sources.map((s) => ({ title: s.title, author: s.author, source: s.source, score: s.score })), null, 2))}</pre>` : ""}
    `;
  };
}

function renderDemo2() {
  host.innerHTML = `
    <h2>Demo 2 · ADK 智能体与确定性裁判（SCAR-3）</h2>
    <p class="panel-desc">3 个异构工具：知识检索（<code>search_ancient_poetry</code>）、纯函数平水韵裁判（<code>verify_poem_rhythm</code>）、云健康巡检（<code>get_system_health</code>）。</p>
    <div class="controls">
      <input id="d2Query" type="text" value="以苏轼中秋意象作七言绝句并汇报云集群状态" style="min-width:340px;" />
      <button class="btn" id="d2Run">下发指令并观察 ReAct 轨迹</button>
    </div>
    <div id="d2Out" class="box">点击按钮查看完整 Thought → Action → Observation 轨迹（上限 3 轮）。</div>
  `;
  document.getElementById("d2Run").onclick = async () => {
    const { data } = await api("/api/demo2/agent", {
      method: "POST",
      body: JSON.stringify({ query: document.getElementById("d2Query").value }),
    });
    const out = document.getElementById("d2Out");
    if (activeTab !== "demo2" || !out) return;
    out.innerHTML = `
      <p><strong>规则意图识别（零模型调用）：</strong>${esc(data.intent.label)}（${data.intent.charCount} 字） · 最大修正轮数：${data.maxRounds}</p>
      <table>
        <tr><th>步骤</th><th>Thought</th><th>Action</th><th>Observation</th></tr>
        ${data.trace.map((t) => `<tr><td>${t.step}</td><td>${esc(t.thought)}</td><td><code>${esc(t.action)}</code></td><td><pre class="code" style="margin:0;">${esc(typeof t.observation === "string" ? t.observation : JSON.stringify(t.observation, null, 2))}</pre></td></tr>`).join("")}
      </table>
    `;
  };
}

async function refreshTasks() {
  const { data } = await api("/api/demo3/tasks");
  const el = document.getElementById("d3Table");
  if (activeTab !== "demo3" || !el) return;
  el.innerHTML = data.tasks.length
    ? `<table><tr><th>Job ID</th><th>Prompt</th><th>Status</th><th>Attempts</th><th>Detail</th></tr>` +
      data.tasks.map((t) => `<tr><td><code>${esc(t.id)}</code></td><td>${esc(t.prompt)}</td><td><strong>${esc(t.status)}</strong></td><td>${t.attempts}</td><td>${esc(t.error || (t.result ? `PASS (${t.result.score})` : "—"))}</td></tr>`).join("") +
      `</table>`
    : `<p style="color:var(--muted);">暂无任务。点击上方按钮发起 5 并发压测。</p>`;
}

function renderDemo3() {
  host.innerHTML = `
    <h2>Demo 3 · Cloud Run + Cloud Tasks 异步削峰（SCAR-4 / SCAR-5A）</h2>
    <p class="panel-desc">瞬间返回 <code>HTTP 202 Accepted</code>，第 5 个请求携带重复 <code>idempotency_key</code> 去重，毒丸任务进入 DLQ 可重放。</p>
    <div class="controls">
      <button class="btn" id="d3Burst">发起 5 并发压测</button>
      <button class="btn danger" id="d3Poison">投递毒丸任务 (进 DLQ)</button>
      <button class="btn secondary" id="d3Replay">重放 DLQ</button>
    </div>
    <div id="d3Msg" class="box" style="margin-bottom:10px;">就绪。</div>
    <div id="d3Table" class="box"></div>
  `;
  refreshTasks();
  clearInterval(taskPollTimer);
  taskPollTimer = setInterval(refreshTasks, 500);
  document.getElementById("d3Burst").onclick = async () => {
    const start = performance.now();
    const runId = Date.now();
    const keys = [`${runId}-1`, `${runId}-2`, `${runId}-3`, `${runId}-4`, `${runId}-4`];
    const results = await Promise.all(
      keys.map((k, i) =>
        api("/api/demo3/submit", { method: "POST", body: JSON.stringify({ prompt: `诗人比拼任务 #${i + 1}`, idempotency_key: k }) })
      )
    );
    const ms = (performance.now() - start).toFixed(1);
    const dedupes = results.filter((r) => r.data.deduplicated).length;
    const msgEl = document.getElementById("d3Msg");
    if (activeTab !== "demo3" || !msgEl) return;
    msgEl.innerHTML = `<strong>5 个请求全部返回 HTTP 202</strong>，总耗时 <strong>${ms}ms</strong>，幂等去重命中 <strong>${dedupes}</strong> 条。`;
    refreshTasks();
  };
  document.getElementById("d3Poison").onclick = async () => {
    await api("/api/demo3/submit", { method: "POST", body: JSON.stringify({ prompt: "毒丸测试消息", poison: true }) });
    if (activeTab === "demo3") refreshTasks();
  };
  document.getElementById("d3Replay").onclick = async () => {
    const { data } = await api("/api/demo3/replay-dlq", { method: "POST" });
    const msgEl = document.getElementById("d3Msg");
    if (activeTab !== "demo3" || !msgEl) return;
    msgEl.textContent = `已从 DLQ 重放 ${data.replayed} 条任务。`;
    refreshTasks();
  };
}

function renderDemo4() {
  host.innerHTML = `
    <h2>Demo 4 · 三层向量检索架构与预过滤对比（SCAR-6）</h2>
    <p class="panel-desc">对比 L1 <code>Memorystore Redis</code> 命中（1.8ms / ~76×）与 L2/L3，以及预过滤 vs. 后置过滤召回率。</p>
    <div class="controls">
      <input id="d4Query" type="text" value="明月几时有" />
      <select id="d4Author">
        <option value="苏轼">苏轼</option>
        <option value="白居易">白居易（原始占 0.57%）</option>
        <option value="李清照">李清照</option>
        <option value="李白">李白</option>
      </select>
      <button class="btn" id="d4Run">执行查询（连续点两次看 Redis 命中）</button>
      <button class="btn secondary" id="d4Flush">清空 L1 缓存</button>
    </div>
    <div id="d4Out" class="box">点击执行对比预过滤与后置过滤。</div>
  `;
  document.getElementById("d4Run").onclick = async () => {
    const { data } = await api("/api/demo4/query", {
      method: "POST",
      body: JSON.stringify({ query: document.getElementById("d4Query").value, author: document.getElementById("d4Author").value }),
    });
    const out = document.getElementById("d4Out");
    if (activeTab !== "demo4" || !out) return;
    out.innerHTML = `
      <div class="kpi-row">
        <div class="kpi"><div class="label">命中层级</div><div class="val" style="font-size:13px;">${esc(data.tier)}</div></div>
        <div class="kpi"><div class="label">耗时</div><div class="val ok">${data.latencyMs}ms</div></div>
        <div class="kpi"><div class="label">加速比</div><div class="val ok">${data.speedup}×</div></div>
      </div>
      <div class="grid-2">
        <div class="box"><h3>✅ 预过滤（WHERE author = '${esc(data.author)}'）</h3><p>命中 <strong>${data.preFilter.count}</strong> 条 · 召回率 <strong>${data.preFilter.recallPct}%</strong></p><pre class="code">${esc(JSON.stringify(data.preFilter.items.map((x) => x.title), null, 2))}</pre></div>
        <div class="box"><h3>⚠️ 后置过滤（全局 limit:100 → 应用筛）</h3><p>命中 <strong>${data.postFilter.count}</strong> 条 · 召回率 <strong>${data.postFilter.recallPct}%</strong></p><pre class="code">${esc(JSON.stringify(data.postFilter.items.map((x) => x.title), null, 2))}</pre></div>
      </div>
    `;
  };
  document.getElementById("d4Flush").onclick = async () => {
    await api("/api/demo4/query", { method: "POST", body: JSON.stringify({ query: "__flush__", flushCache: true, useCache: false }) });
    const out = document.getElementById("d4Out");
    if (activeTab !== "demo4" || !out) return;
    out.textContent = "已清空 Memorystore Redis L1 缓存。";
  };
}

function renderDemo5() {
  host.innerHTML = `
    <h2>Demo 5 · 多模态看图赋诗 + 古籍入库闭环（SCAR-7A / 7B）</h2>
    <p class="panel-desc">前半是三天里唯一一次学员亲手参与环节（开场声明：上传仅存内存临时区，课后清空）；后半把古籍提取结果写回 Demo 1 索引。</p>
    <div class="grid-2">
      <div class="box">
        <h3>环节一：看图赋诗 + Model Armor 注入拦截</h3>
        <div class="controls" style="margin-top:8px;">
          <select id="d5Photo">
            <option value="huanghelou">🏛️ 黄鹤楼（兜底照片 1）</option>
            <option value="xihu">🌄 西湖秋月（兜底照片 2）</option>
            <option value="group">👥 课堂合影（兜底照片 3）</option>
          </select>
          <label class="chk"><input id="d5Inject" type="checkbox" /> 模拟间接 Prompt 注入</label>
        </div>
        <div class="controls">
          <button class="btn" id="d5Vision">生成格律诗</button>
          <button class="btn secondary" id="d5Purge">清空临时上传</button>
        </div>
        <div id="d5VisionOut"></div>
      </div>
      <div class="box">
        <h3>环节二：竖排古籍 OCR → 4 指标门禁 → 写回 Demo 1 索引</h3>
        <div class="controls" style="margin-top:8px;">
          <button class="btn" id="d5Ocr">运行古籍管线并入库</button>
        </div>
        <div id="d5OcrOut">点击按钮运行竖排古籍抽取并写入 live index，随后切回 Demo 1 查询验证闭环。</div>
      </div>
    </div>
  `;
  document.getElementById("d5Vision").onclick = async () => {
    const { data } = await api("/api/demo5/vision-poem", {
      method: "POST",
      body: JSON.stringify({
        photoId: document.getElementById("d5Photo").value,
        simulateInjection: document.getElementById("d5Inject").checked,
      }),
    });
    const out = document.getElementById("d5VisionOut");
    if (activeTab !== "demo5" || !out) return;
    out.innerHTML = data.blocked
      ? `<p style="color:var(--bad);"><strong>🚫 Model Armor 已拦截：</strong>${esc(data.guard.reason)}</p>`
      : `<p style="color:var(--ok);"><strong>✅ 安全通过</strong>（当前内存上传：${data.activeUploads}）</p><pre class="code">${esc(data.poem)}</pre>`;
  };
  document.getElementById("d5Purge").onclick = async () => {
    const { data } = await api("/api/demo5/uploads", { method: "DELETE" });
    const out = document.getElementById("d5VisionOut");
    if (activeTab !== "demo5" || !out) return;
    out.innerHTML = `<p>已清空 ${data.purged} 份临时上传。</p>`;
  };
  document.getElementById("d5Ocr").onclick = async () => {
    const { data } = await api("/api/demo5/ocr-ingest", { method: "POST" });
    loadStatus();
    const out = document.getElementById("d5OcrOut");
    if (activeTab !== "demo5" || !out) return;
    out.innerHTML = `
      <p style="color:var(--warn);"><strong>朴素横向 OCR 失败点：</strong>${esc(data.naiveHorizontalOcrError)}</p>
      <table><tr><th>质量指标</th><th>实测</th><th>风险阈值</th></tr>
      ${data.qualityMetrics.map((m) => `<tr><td>${esc(m.name)}</td><td><strong>${esc(m.value)}</strong></td><td>${esc(m.threshold)}</td></tr>`).join("")}</table>
      <p style="color:var(--ok);margin-top:8px;"><strong>✅ 已入库 Demo 1 索引！</strong>回到 Demo 1 提问：<code>${esc(data.closedLoopTestQuery)}</code></p>
    `;
  };
}

async function renderDemo6() {
  const { data } = await api("/api/demo6/observability");
  if (activeTab !== "demo6") return;
  const total = Math.max(...data.spans.map((s) => s.startMs + s.durationMs), 1);
  host.innerHTML = `
    <h2>Demo 6 · Secret Manager 免密与 OpenTelemetry 瀑布图（SCAR-7C）</h2>
    <p class="panel-desc">零明文密钥扫描 + 6 要素终端用户审计日志 + Cloud Trace 瀑布图 + 2 条 Cloud Logging 核心查询。</p>
    <div class="kpi-row">
      <div class="kpi"><div class="label">明文密钥扫描</div><div class="val ok">${data.secretAudit.plaintextKeyMatches} 命中</div></div>
      <div class="kpi"><div class="label">认证模式</div><div class="val" style="font-size:12px;">${esc(data.secretAudit.authTier)}</div></div>
    </div>
    <div class="box">
      <h3>OpenTelemetry 链路瀑布图（Cloud Trace）</h3>
      ${data.spans.map((s) => {
        const left = (s.startMs / total) * 100;
        const width = Math.max((s.durationMs / total) * 100, 1.2);
        return `<div class="wf-row"><span class="wf-name">${esc(s.name)}</span><div class="wf-track"><div class="wf-bar" style="left:${left}%;width:${width}%;"></div></div><span class="wf-ms">${s.durationMs}ms · ${esc(s.status)}</span></div>`;
      }).join("")}
    </div>
    <div class="grid-2">
      <div class="box">
        <h3>两条必存 Cloud Logging 查询</h3>
        ${data.loggingQueries.map((q) => `<p style="margin-top:6px;"><strong>${esc(q.name)}</strong></p><pre class="code">${esc(q.query)}</pre>`).join("")}
      </div>
      <div class="box">
        <h3>6 要素审计日志（对比坏示例 backend-sa）</h3>
        <pre class="code">${esc(JSON.stringify(data.auditLogs.slice(0, 2), null, 2))}</pre>
      </div>
    </div>
  `;
}

function render(tab) {
  clearInterval(taskPollTimer);
  activeTab = tab;
  document.querySelectorAll(".nav-card").forEach((b) => b.classList.toggle("active", b.dataset.tab === tab));
  if (tab === "demo1") renderDemo1();
  else if (tab === "demo2") renderDemo2();
  else if (tab === "demo3") renderDemo3();
  else if (tab === "demo4") renderDemo4();
  else if (tab === "demo5") renderDemo5();
  else if (tab === "demo6") renderDemo6();
}

document.querySelectorAll(".nav-card").forEach((btn) => {
  btn.addEventListener("click", () => render(btn.dataset.tab));
});

loadStatus();
render("demo1");

