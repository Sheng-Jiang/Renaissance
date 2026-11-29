# AI Training — where things stand

*Session summary: what the material showed, what we produced, and what is still open.*
*15 September 2026*

---

## 1. The direction you set

**Out:** ITIL, CISA and TOGAF as *subjects*. The credentials stay as substrate — they are why your judgment is worth something — but they are not products any more.

**Still running:** project management engagements through NLC.

**In:** AI-related training only, on two axes —
- **AI as content** — AI is what is taught.
- **AI as delivery form** — AI changes how training is delivered.

**Scope, corrected mid-session:** China Mobile is one channel of several, not the target. The business needs a broader enterprise base.

---

## 2. What the four folders actually contain

### Renaissance (`~/Developer/Renaissance`)
Eight modules × five days of AI-augmented developer curriculum. Marp Markdown slides with PPTX exports, exercises, labs. ~200 files. Plus a packaged 3-day "Building AI Agents" intensive with three instructor guides, and an earlier 5-day proposal. Spine is the Nanobot → NanoClaw → ClawSwarm → OpenClaw ladder; tools are Claude Code, Kiro, Antigravity.

*Assessment:* strong content, wrong buyer. It targets mid-level engineers becoming polymath builders — a bootcamp product, sold to a training operator or engineering L&D. It is English-language, aimed at a Western developer audience you have no channel into. Best understood as a **content quarry**, not a product. The Quality Gate is the most distinctive thing in it.

### Delivery Materials (external drive)
~2,380 files, 9.1 GB, 30 course series, ITpreneurs era. Axelos/ITIL dominant. Newest substantive content 2017–2018. **Zero AI content.** 1,171 files carry `_ITp` branding — licensed courseware, not your IP.

*Assessment:* worth nothing as content and not yours to repurpose. Its one contribution was the kit anatomy (IG / SH / PPT / RoadMap, semantically versioned) — and even that turned out to be something you already practise. Keep one kit as a structural specimen; the other 9 GB is a business you have left.

### 堂授课程 — 云标准云审计 and IT架构 (OneDrive, Huawei channel)
Your own courseware. **云标准云审计**: 2021–2024, ~16 provincial accounts — 重庆, 山西, 贵州, 中移在线, 辽宁, 陕西, 湖北, 河北, 新疆, 内蒙古, 山东, 江西, 广东, 江苏 (two cohorts), 福建, 上海. **IT架构**: 广西 and 浙江, multiple cohorts, 2020–2024. Certification outcomes attached (中国移动新动能认证, 云安全评估高级工程师).

*Assessment:* this is the proof that you can run enterprise training at scale in Chinese, through a channel, with a certification, repeatedly. The kits are more complete than Renaissance — 讲义, 课表, 课程大纲, 试题表, 模拟题, 知识点总结, 开班胶片, cases with grading, a serious 参考资料 library.

### Umicore (OneDrive, NLC channel)
Advanced PM training at Jiangmen (China) and Cheonan (Korea), rounds 1 and 2, modules PM1 and PM2-3, 2025–2026. 5-day design with LMS self-study between classroom blocks. The CAT-X case study with annexes and sample answers.

*Assessment:* a different delivery model entirely — facilitated, case-driven, group-work-heavy, output captured on flipcharts. And the highest-quality single artifact across all four folders is the CAT-X case.

---

## 3. What the material showed about how you work

Evidence-based, including the parts that are not flattering.

**You build cases where the gaps are the lesson.** CAT-X has an approved scope and a signed charter, then: WBS auto-generated from a template and barely adjusted, team partially defined, R&R never completed, budget high-level and stale, stakeholders identified but *never written down*, risk log empty. Then five shocks on genuinely different vectors — geopolitical, contractual, capacity, customer scope, social licence — each requiring a different instrument. That structure is deliberate and it is not something a model can produce.

**You ground fiction in real technical substance.** Fluidized bed coating, LaCl₃ gas, NMC chemistry, coin-cell evaluation, gate reviews, the actual Umicore PMO structure. The case is credible to the people in the room because the details hold.

**You grade by naming the specific reasoning error.** 「考察业务流程过早进入对系统的讨论」/「应注意区分机场升级改建 不等同于 信息系统建设」— not a score against a rubric, a diagnosis of where the thinking went wrong. This is the same instinct as the Renaissance Quality Gate, operating four years earlier in Chinese.

**You adapt to the room and you record the adaptation.** The 课程总结 template captures cohort make-up, a prior-knowledge read, and what you changed in response. 江苏 二期 and 湖北 both got expanded regulatory framing because the cohorts were business and operations people. That pairing — a promise to adapt, and a record of the adaptation made — is a genuine quality loop that most training practices don't have.

**You have been experimenting with AI already.** CAT-X run through OpenAI, Gemini and Grok. AI-generated video for the Korea round-2 cohort, including in Korean. Gamified learning PDFs. This is not a standing start.

**You version, but inconsistently, and fork per delivery.** `v2.7`, `-2024` and `1.1.1` are three schemes in one practice. 江西, 山东 and 辽宁 each hold their own 58–60 MB copy of the same deck at four different version numbers — roughly half a gigabyte of near-duplicates with no canonical source and no way for a correction in one province to reach the others. This is the single clearest argument for single-sourcing anywhere in your material, and it comes from your own operation rather than from theory.

**Your archives mix categories.** Expense claims, invoices, travel documents, visa and passport material, and personal records sit inside courseware trees. 山东移动 also holds what look like China Mobile internal documents (政务云计算平台国产密码支撑与应用方案, an IDC 应急处理总结报告). Worth separating and worth checking retention on the latter before any of this becomes a source repository.

**You operate three channels with different rules.** Huawei → China Mobile (client-controlled forms, certification-backed, Chinese). NLC → multinational subsidiaries (facilitated, case-driven, English/Korean, flipchart output). Direct Chinese market. They do not share a delivery model, and a product that assumes one will not fit the others.

---

## 4. What we produced

| Document | What it is |
|---|---|
| `courseware-kit-schema-v0.1.md` | Kit schema derived from the legacy ITpreneurs structure. Superseded, kept for the derivation. |
| `courseware-kit-schema-v0.2.md` | The working version. Grounded in your own Huawei kits. Adds the two classes v0.1 could not see — **client-controlled artifacts** and a **client acceptance spec** — plus delivery telemetry. Appendix A converts Huawei's 试题交付质量要求 into twelve machine-checkable validator rules. |
| `case-simulation-brainstorm.md` | Working notes on AI-facilitated case teaching. Ground-truth architecture, the CAT-X mapping, engine/world-pack economics, constraints, undeveloped threads. |

**The two ideas most worth carrying forward from v0.2:**

*Class B artifacts.* Some things in a kit are not authored to your format at all — the 课表 sits on China Mobile's form with a 拟制/批准 signature block; the 试题导入模板 is the 新动能 system's 35-column schema. Content quality decides whether a course is *good*; Class B compliance decides whether it can be *run*. Independent AI courseware almost never has this layer, which is why it loses to weaker content from an incumbent.

*Appendix A.* Huawei supplied a written definition of done — item counts by course length, 5:2:3 type ratio, difficulty mix by course level, source traceability, prescribed wording. Ten of the twelve derived rules are fully automatable. That is the most concrete "AI as delivery form" target found anywhere in the material.

---

## 5. The finding that reframed the brainstorm

The CAT-X folder already contains model-generated assessments. The OpenAI one is competent — traffic lights, five risks with impact, probability, named owner, concrete mitigation. A participant could reproduce it in ninety seconds.

**Asking learners to produce the analysis is already a dead exercise.** Not soon — now.

But the model produced the textbook-correct generic answer. It doesn't know whether Peterson will approve external contractors, how a Umicore SteerCo reacts to a RED schedule with no recovery plan, or that promising the municipality a demonstration of innocuity starts a clock you can't control.

**So the design shift: stop asking learners to produce the analysis. Make them discover it, then defend it.**

The architectural consequence is one decision — **a fixed ground truth that no character has full access to**. Characters receive only their own slice plus a disclosure policy; a scoring agent sees the output and the ground truth but never talks to the learner. That makes leakage impossible by construction rather than discouraged by instruction, and it makes facts genuinely discoverable rather than improvised.

Applied to CAT-X, four things are missing and the world already exists: partition the facts among characters, add the SteerCo pushback loop, capture structured artifacts instead of flipchart photographs, score against your existing sample answers.

---

## 6. Open decisions

**The first build.** Three candidates, and the highest-value is not the most buildable:

- *Capability instrumentation programme* — highest value, hardest sale. The deliverable to the sponsor becomes a capability map rather than an attendance certificate, and it produces a diagnostic the client will pay consulting money to remediate. Requires selling a new metric to buyers who currently buy pass rates.
- *AI-wrapped classroom* — pre-course diagnostic, in-class copilot, 90-day tail. Sells into existing channels next quarter without changing how you are bought.
- *Case simulation with discovery and defence* — most distinctive, builds on cases that already exist.

**Language for the first prototype** — English or Chinese, undecided.

**Which channel the AI course targets first.** The Huawei route has a proven path and fixed constraints; the NLC and direct accounts give you format control.

---

## 7. Flags

- **CAT-X is confidential** — Umicore INTERNAL, training use only, Umicore entities only. It is a pattern, not a showable asset. Anything used in a sales conversation needs an original case built to the same structure.
- **The world #2 test.** If the second simulation world costs as much to author as the first, this is bespoke consulting wearing a product costume. Prove the templating before scaling the ambition.
- **Model layer must be swappable** — domestic or on-prem for SOE clients, possibly the reverse for multinational subsidiaries. A design constraint, not a footnote.
- **Appendix A was transcribed from a 2021 copy** of the Huawei spec. Re-confirm before it gates a real delivery.
- **Housekeeping** before any of this becomes a source repository: separate personal and administrative material from courseware, check retention on the client internal documents, and declare one deck version canonical.
