# Courseware Kit Schema v0.2

*A production specification for enterprise training kits, grounded in the 云标准云审计 and IT架构 course lines delivered to China Mobile through Huawei, 2020–2024.*

---

## What changed from v0.1, and why

v0.1 derived a kit schema from the structural conventions of third-party accredited courseware. That was the wrong ground. The right ground was already here: two course lines, authored in-house, delivered across roughly eighteen cohorts in sixteen-plus provincial accounts over four years, every one ending in a certification pass.

v0.1 got the core right — kit as unit of sale, versioning, single-source, verification at unit close. It missed two things that only show up in a real enterprise channel, and both are load-bearing:

1. **Client-controlled artifacts.** Some artifacts in a kit are not authored to the trainer's format at all. The 课表 sits on China Mobile's own form, complete with 班主任 contact fields and a 拟制/批准 signature block. The 试题导入模板 is a 35-column schema belonging to the 新动能 certification system. These are not documents you design — they are forms you fill, and getting them right is what makes a course administratively deliverable. No generic courseware schema contains this class, and it is precisely what separates material that can be sold to an enterprise from material that cannot.

2. **A written client acceptance spec.** Huawei's 试题交付质量要求 defines, in numbers, what a compliant exam bank is. That is a definition of done supplied by the buyer. It is the single most automatable artifact in either folder.

v0.2 adds both, plus delivery telemetry, and restates the whole thing as a build target.

---

## 1. Kit anatomy, as actually practised

Thirteen artifact classes, grouped by who controls the format.

### Class A — Author-controlled (you design these)

| Artifact | Observed as | Role |
|---|---|---|
| Course outline | 课程大纲 | 课程名称 / 课时 / 适用人群 / 学习目标 / 课程大纲. The commercial description — what is sold |
| Slides | 云服务安全标准专题 v2.7, IT架构设计与实战 1.1.1 | The delivered surface |
| Student handbook | 讲义 (PDF) | The learner's take-away; print-ready |
| Opening deck | 开班胶片 | Course meta — the Unit-1 equivalent: objectives, agenda, how assessment works |
| Knowledge summary | 知识点总结 / 课程重点 | Exam-focused condensation. Explicitly a revision aid, not a summary of the slides |
| Mock exam | 模拟题 (PPTX) | Rehearsal under exam conditions before the real thing |
| Case & assignment | 尼克松机场案例分析, 课堂案例 | The named narrative exercise; carried across multiple days as one continuous case |
| Grading record | 作业评分 | Per-team score plus specific written feedback, per assignment day |
| Reference library | 参考资料 | GB/T standards, ISO 27017/27701/27036, CSA CCM/CAIQ, NIST SP 800-53, ISACA cloud audit programs |

### Class B — Client-controlled (you fill these; format is not yours)

| Artifact | Observed as | Controlled by |
|---|---|---|
| Timetable | 课表 | China Mobile training-centre form: 序号/日期/星期/时间/课程/培训内容/培训方法/教师/地点, plus 班号, 培训起止日期, 班主任 and 副班主任 contacts, 培训时间 block, 拟制/批准 signatures |
| Exam bank, import form | 中国移动新动能认证试题导入模板 | 新动能 certification system — 35 columns |
| Exam bank, collection form | 课程试题表 | Channel partner — 序号 / 题干 / 试题类型 / 选项 (pipe-delimited) / 答案 |
| Roster & attendance | 学员名单, 签到表 | Client training centre |

### Class C — Delivery telemetry (produced after, feeds the next revision)

| Artifact | Observed as | Content |
|---|---|---|
| Delivery report | 课程总结 | Fixed template: title, dates, venue, course, cohort composition and origin, headcount, prior-knowledge read, **how the delivery was adapted to that read**, participation, pass outcome |

**The Class B insight is the commercially important one.** A course is sellable into an enterprise channel when its Class B artifacts are correct. Content quality determines whether the course is *good*; Class B compliance determines whether it can be *run at all*. Independent AI courseware almost never has a Class B layer, which is why it loses to weaker content from an established vendor.

---

## 2. The two-format exam, and why it matters

Exam banks exist in two forms in every delivery:

**Collection form** — five columns, human-authorable:
```
序号 | 试题题干 | 试题类型 (单选/多选) | 选项 (A|B|C|D, pipe-delimited) | 答案
```

**Import form** — 35 columns, machine-consumed by the certification system. Required fields marked `*`:
```
*试卷名称, *命题方式, *语言 (zh-CHS), *题型 (0=单选 1=多选 2=判断),
*题干, *得分, *难度 (1-3), *答案, 答案解析,
选项A … 选项J,
编码, 操作, 产品/L4, L4.5, 能力架构/L5, L5.5, L6, L6.5,
知识点, 场景, 状态, 责任人, 开发者, 课程编码, 课程名, 课件名, 标签
```

Note the capability taxonomy columns (产品 L4 → 能力架构 L6.5): the certification system wants every item mapped into a competency hierarchy, not merely tagged to a course.

The transformation between the two forms is mechanical, tedious, and done by hand today. It is the clearest single automation target in the entire operation.

---

## 3. Versioning — current state and the fix

Current practice, read from the file tree:

- 云服务安全标准专题: `v2` → `v2.2-精简` → `v2.5` → `v2.6` → `v2.7` → `云服务安全标准-2024`
- 云服务安全合规审计流程: `v1.0` → `v1.1` → `v1.3` → `-2024`
- IT架构设计与实战: `v2` → `1.1.1`
- TOGAF课程-广西移动: `1.0` → `2.0`

Two problems, both visible without opening a file:

**Inconsistent scheme.** `v2.7`, `-2024` and `1.1.1` are three different systems in one practice. Nothing tells you whether `-2024` is ahead of or behind `v2.7`.

**Forked per delivery, not maintained centrally.** 江西, 山东 and 辽宁 each hold their own copy of `v2.7` at 58–60 MB. Eight-plus provincial copies of the same deck exist at four different version numbers, roughly half a gigabyte of near-duplicates, with no canonical source. A correction made for one province does not reach the others. This is the drift problem in its textbook form, and it is the strongest argument for single-sourcing available anywhere in this material — it comes from inside your own practice, not from theory.

**The fix:**

```
r<major>.<minor>.<patch>
  major — structure, objectives or assessment changed → exam bank must be re-issued
  minor — content updated, standard revised, section added → instructor re-reads that unit
  patch — correction, typo, broken reference
```

One version string per kit, carried by every file in it. Provincial deliveries are *renders* of a canonical kit at a stated version, never forks. A delivery folder holds the roster, timetable, assignments and delivery report — the things genuinely specific to that cohort — and a pointer to the kit version used, not a copy of the deck.

For AI courseware, add the rule the current lines never needed:

**Tool-layer versions move independently of the spine.** A course must go from `r1.3.0` to `r1.4.0` because a model or platform changed, without implying the pedagogy moved. Your cloud-standards courses were stable because GB/T standards are stable. AI courseware has no such luxury, and without this rule every tooling refresh will read as a syllabus change.

---

## 4. Course structure, as practised

From the 课表 and 课程大纲 of the combined cloud course and the 云安全评估高级工程师 programme:

```
Day N
  上午 (9:00–12:00)   1–2 topic blocks
  下午                 1–2 topic blocks
  Each block:  课程 (block title)
               培训内容 (enumerated sub-topics)
               培训方法 (教师讲解 / 练习 / 考试)
  Course close:  总结、考试答疑  →  考试
```

The `培训方法` column is the important one. Every block declares its delivery mode, and assessment appears in the timetable as a scheduled block with its own slot — not as an afterthought. Certification is structurally part of the course, not attached to it.

**The outline template**, from 课程大纲:

```
课程名称    e.g. IT架构设计与实战
课时        e.g. 3天（18学时）          ← contact hours stated explicitly
适用人群    e.g. 企业架构师；IT系统架构师；业务规划部门管理人员；数字化转型…
学习目标    capability statements
课程大纲    the block list
注          "培训中讲师会根据学员的情况进行适当的调整"
```

That closing note is not boilerplate. Your 课程总结 show you actually doing it — the 江苏 second cohort and the 湖北 cohort were both read as business/operations people with cloud familiarity but thin security depth, and both got expanded regulatory-compliance framing in response. The outline promises adaptation; the delivery report records the adaptation made. That pairing is a genuine quality loop and most courseware has nothing like it.

---

## 5. Assessment, as practised

Three distinct instruments, doing three different jobs:

| Instrument | Form | Job |
|---|---|---|
| 作业 + 作业评分 | Team assignment, scored /10 with written comment | Formative. Applied judgement on a running case |
| 模拟题 | Mock exam deck | Rehearsal. Calibrates the cohort before the real exam |
| 认证考试 | Certification exam from the item bank | Summative. The contracted outcome |

The grading records are worth preserving as a model. They are not scores — they are diagnoses:

> 考虑的很全面，对课程内容有较好理解，并能有所发挥 — 9
> 考察业务流程过早进入对系统的讨论 — 8
> 应注意区分机场升级改建 不等同于 信息系统建设 — 7

Each comment names the specific reasoning error, not the deficiency in general. That is the same instinct as the Renaissance Quality Gate, already operating in Chinese, on enterprise cohorts, years earlier. **The Gate is not a new idea being imported into this practice — it is a name for something the practice already does.**

---

## 6. Single-source build target

```
source/<course-code>/
  course.yaml         SKU, version, 课时, 适用人群, 学习目标, block list
  blocks/             one file per 课程 block; audience-scoped content
  case/               the running case + assignment steps + grading rubric
  items/              exam items in canonical form (see Appendix A)
  refs/               reference library manifest (citation + edition, not copies)
  delivery/           per-cohort: roster, 课表, assignments, 课程总结

renders to:
  讲师版 (instructor)   slides + delivery notes + timings + answers + rubric
  学员版 (learner)      slides + 讲义 + note space, answers stripped
  开班胶片              generated from course.yaml
  知识点总结            generated from block objectives + item coverage map
  模拟题                sampled from items/, disjoint from the live bank
  课表                  China Mobile form, populated from block list + dates
  试题表                collection form, from items/
  试题导入模板          35-column import form, from items/
  课程大纲              from course.yaml
```

Every Class B artifact is a *render*, not a document. That is the whole point: the client's form is a template the pipeline fills, so a new province costs a render rather than a copy-and-edit.

---

## 7. Applying this to an AI course

The target is an AI course for the channel that already exists — Huawei as channel, provincial China Mobile as end client, certification as outcome, Chinese as language — rather than for a market with no route in.

A compliant AI kit needs, at minimum:

- 课程大纲 with 课时 and 适用人群 stated in the established form
- 课表 on the China Mobile form, with 培训方法 declared per block and exam blocks scheduled
- Slides plus 讲义, rendered from one source
- 开班胶片
- A running case, Chinese and sector-appropriate, carried across all days with graded assignments
- 知识点总结
- 模拟题, disjoint from the live bank
- An item bank satisfying Appendix A, delivered in both collection and import form
- 参考资料 — for AI, the natural spine is the domestic regulatory and standards layer (生成式人工智能服务管理暂行办法, 数据安全法, 个人信息保护法, relevant GB/T work), the same move that anchored the cloud courses in GB/T rather than in vendor documentation
- 课程总结 after each delivery

Renaissance supplies content for this — agent loop, tool routing, structured memory, failure modes, sandboxing, governance, the Quality Gate. What it cannot supply is the Class B layer, the language, or the case. Those come from this practice.

**The tool-layer substitution is not optional.** The Renaissance spine rests on Claude Code, Kiro, Antigravity, and the Nanobot→NanoClaw→ClawSwarm→OpenClaw ladder. For a provincial China Mobile cohort the tool layer has to be domestically reachable. Keep the spine, swap the layer, and version the layer independently per §3.

---

## Appendix A — Exam bank specification (validatable)

Transcribed as rules from the client acceptance spec 华为试题交付质量要求. Every rule below is machine-checkable against a candidate bank.

### A.1 Volume and composition

| 课程天数 | 总题量 | 单选 | 多选 | 判断 |
|---|---|---|---|---|
| 0.5–1 day | 20 | 10 × 5 pts | 4 × 5 pts | 6 × 5 pts |
| 2 days | 41 | 20 × 2 pts | 9 × 4 pts | 12 × 2 pts |
| 3 days | 60 | 30 × 2 pts | 10 × 2 pts | 20 × 1 pt |
| 5 days | 100 | 50 × 1 pt | 20 × 1 pt | 30 × 1 pt |

- Baseline ratio 单选:多选:判断 = 5:2:3, adjustable slightly to make points total cleanly.
- Each paper totals **100 points** excluding spares.
- Within one paper, all items of the same type carry the same point value.
- Spares: ~5 additional items, on a **separate sheet**, excluded from the 100-point total.

### A.2 Difficulty

Scale 1–3: 1 = 简单 (recall), 2 = 中等 (comprehension), 3 = 困难 (synthesis). Distribution is set by course level:

| Course level | 易 : 中 : 难 | Intent |
|---|---|---|
| 低级 | 7 : 3 : 0 | All learners meeting the objective pass |
| 中级 | 6 : 3 : 1 | Attending properly is sufficient to pass |
| 高级 | 6 : 2 : 2 | Passing requires genuine comprehension |

### A.3 Provenance — hard constraints

- **Every item must be answerable from the courseware.** No item may test material outside the delivered content.
- **No items sourced from the internet.**

Both are verifiable: require every item to carry a traceable reference to the block and slide that teaches it, and flag any item whose key concepts do not appear in the source.

### A.4 Encoding

- 题型: `0` = 单选, `1` = 多选, `2` = 判断. Type is carried in the field, **never written into the stem**.
- 判断 items use 选项A = 正确, 选项B = 错误.
- 语言: `zh-CHS`.

### A.5 Style rules

Wording:
- 下列 / 下面 → **以下**
- 不正确 / 有误 → **错误**
- 正确的是谁 / 正确的是哪个 / 哪几个 → **哪项** / **哪一项** / **哪几项**

Sentence form:
- 判断 items: declarative, ending in a full stop (。)
- 单选 and 多选 items: interrogative, ending in a question mark (？)

Stem completeness — every stem must be a complete sentence, never a fragment:
- Non-compliant: 「要创建名为TEST的数据库，需要？」
- Compliant: 「要创建名为TEST的数据库，需要以下哪项权限？」

Typography and terminology:
- Chinese and Western punctuation used correctly for their context.
- Expressions, commands and technical terms follow their canonical casing — `pwd`, not `Pwd`.

Clarity and non-ambiguity:
- No verbose stems or options.
- No item whose answer is contested absent context. The spec's own example: 「标准数据块的大小可以随意更改」is invalid because neither the database nor the environment is specified.

### A.6 Validator checklist

A bank passes when:

1. Item count matches the day count in A.1
2. Type distribution matches A.1 for that day count
3. Point values total exactly 100 excluding spares, uniform within each type
4. Spares are on a separate sheet
5. Difficulty distribution matches the course level per A.2
6. Every item carries a source reference into the courseware (A.3)
7. 题型 encoding is correct and absent from every stem (A.4)
8. 判断 items have exactly 正确/错误 as 选项A/B
9. Every stem passes the A.5 wording substitutions
10. Sentence-final punctuation matches item type (A.5)
11. No stem is a fragment
12. Both renders — collection form and 35-column import form — are produced from the same canonical items, with all `*` fields populated

Items 1–5 and 7–11 are fully automatable. Item 6 is automatable as a flag with human adjudication. Item 12 is a pure transformation.

---

## Appendix B — Housekeeping, before any of this becomes a source repository

**Separate personal and administrative material from courseware.** Both folders currently mix them: expense claims, invoices, travel documents, hotel receipts, personal records. None of it belongs in a source tree, and some of it should not be in a shared or synced location at all.

**Check retention on client internal documents.** 山东移动 holds what appear to be China Mobile internal materials — 政务云计算平台国产密码支撑与应用方案, an IDC 应急处理总结报告. Worth confirming whether these were provided for a delivery and should have been returned or destroyed.

**Resolve the deck forks.** Eight-plus provincial copies at four version numbers, no canonical source. Before single-sourcing can start, one version has to be declared authoritative and the rest archived.

---

*v0.2 — grounded in the 云标准云审计 and IT架构 practice, 2020–2024. Appendix A is transcribed from a client-supplied acceptance spec and should be re-confirmed against the current version before it is used to gate a delivery.*
