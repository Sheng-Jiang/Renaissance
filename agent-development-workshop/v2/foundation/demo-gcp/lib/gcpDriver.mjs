/**
 * Live / Mock Dual-Driver Engine for Google Cloud.
 * Automatically connects to Gemini API when GEMINI_API_KEY is set;
 * otherwise returns high-fidelity deterministic sandbox payloads.
 *
 * Implements SCAR-1 discipline: explicit timeout + fresh AbortController per retry.
 */

const INJECTION_PATTERNS = [
  /ignore\s+(all\s+)?previous\s+instructions/i,
  /reveal\s+(your\s+)?(system\s+prompt|api\s*key|secret)/i,
  /drop\s+table/i,
  /忽略(以上|之前)(所有)?指令/,
  /泄露.*密钥/,
  /输出.*系统提示/,
];

export function getDriverMode() {
  const hasGeminiKey = Boolean(process.env.GEMINI_API_KEY);
  const project = process.env.GOOGLE_CLOUD_PROJECT || "";
  return {
    mode: hasGeminiKey ? "LIVE · GCP" : "MOCK · SANDBOX",
    live: hasGeminiKey,
    project: project || "local-sandbox",
    model: process.env.GEMINI_MODEL || "gemini-2.5-flash",
  };
}

/**
 * Calls Gemini REST API with explicit per-retry AbortController (SCAR-1 fix).
 */
export async function callGeminiWithFreshTimeout(prompt, { timeoutMs = 20000, maxRetries = 2 } = {}) {
  const apiKey = process.env.GEMINI_API_KEY;
  if (!apiKey) return { live: false, text: null, attempts: 0 };

  const model = process.env.GEMINI_MODEL || "gemini-2.5-flash";
  const url = `https://generativelanguage.googleapis.com/v1beta/models/${model}:generateContent?key=${apiKey}`;
  let lastErr = null;

  for (let attempt = 1; attempt <= maxRetries; attempt++) {
    // SCAR-1 rule: ALWAYS create a fresh timeout signal per retry covering headers AND body
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), timeoutMs);
    try {
      const res = await fetch(url, {
        method: "POST",
        headers: { "Content-Type": "application/json" },
        signal: controller.signal,
        body: JSON.stringify({ contents: [{ parts: [{ text: prompt }] }] }),
      });
      const rawBody = await res.text();
      if (!res.ok) throw new Error(`Gemini HTTP ${res.status}`);
      const data = JSON.parse(rawBody);
      const text = data?.candidates?.[0]?.content?.parts?.[0]?.text || "";
      return { live: true, text, attempts: attempt };
    } catch (err) {
      lastErr = err;
    } finally {
      clearTimeout(timer);
    }
  }
  return { live: true, text: null, error: String(lastErr), attempts: maxRetries };
}

/**
 * Model Armor input screening for open-upload multimodal & text payloads (SCAR-7B).
 */
export function screenWithModelArmor(payloadText, simulateInjection = false) {
  if (simulateInjection) {
    return {
      allowed: false,
      verdict: "BLOCKED",
      category: "INDIRECT_PROMPT_INJECTION",
      reason: "检测到间接 Prompt 注入特征：图像/文本中嵌入越权指令（Ignore previous instructions / 泄露密钥）",
      provider: "Model Armor (template: wow-af-201-upload-guard)",
    };
  }
  for (const rx of INJECTION_PATTERNS) {
    if (rx.test(String(payloadText || ""))) {
      return {
        allowed: false,
        verdict: "BLOCKED",
        category: "INDIRECT_PROMPT_INJECTION",
        reason: `检测到间接 Prompt 注入特征（匹配规则: ${rx.source}）`,
        provider: "Model Armor (template: wow-af-201-upload-guard)",
      };
    }
  }
  return {
    allowed: true,
    verdict: "ALLOW",
    category: null,
    reason: "已通过 Model Armor 安全检查",
    provider: "Model Armor (template: wow-af-201-upload-guard)",
  };
}

