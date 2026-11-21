# AI for Exam-Based Certification: PMP in China

*Research brief, 16 Sep 2026. For the AI Training project.*

---

## 1. Market facts (with one correction)

| Metric | Figure | Source |
|---|---|---|
| Mainland China test-takers, 2023 | **243,300** | PMI data cited by 环球网校 (Nov 2024) |
| Cumulative test sittings, mainland, end-2023 | ~1.2 million | same |
| Valid PMP holders, mainland, end-2023 | **>600,000** | same |
| China's share of global PMP holders | ~35% | same |
| Candidate industries | IT 47.8%, manufacturing 18.9%, finance 5.0%, R&D services 4.1%, construction 3.8% | same |
| Exam fee (Chinese exam) | ¥3,900 first attempt / ¥2,500 retake | 中国教育在线 |
| 2026 mainland sittings | 14 Mar, 14 Jun, 12 Sep, 5 Dec | 中国教育在线, PMI China |

**Correction:** the "more than half a million" figure is the number of **certificate holders**. The number of people **taking the exam each year** is about **240k** (2023). Both numbers matter, but for different products:

- **~240k a year** is the exam-prep market: one-off purchases, very price-sensitive.
- **~600k holders** is the renewal and upskilling market. Holders need 60 PDUs every 3 years, so this is recurring revenue, and it's less regulated.

## 2. Why 2026 is a turning point: two changes at once

**A. Content change: new Exam Content Outline (ECO)**
- Global switch on 9 Jul 2026. The first new-ECO sitting in mainland China is **5 Dec 2026**. 12 Sep 2026 was the last sitting on the old outline.
- Domain weights: People 42→33%, Process 50→41%, **Business Environment 8→26%**.
- New item types: graphic and exhibit-based items (e.g. burn-down charts, traceability matrices) and longer case scenarios. PMI China's page says 180 items in 240 minutes. Some training firms quote 185 items, so check the official number.
- AI shows up in the ECO only as project context. There's no AI domain. The PMBOK 8th edition is a reference, not the basis of the exam.
- **Effect:** incumbents built their question banks over ten years, and much of that bank is now out of date. Whoever can produce good new-format items fastest has a head start. AI-assisted item generation fits this well.

**B. Channel change: who can deliver the 35 contact hours**
- From Q4 2026, PMI China will only recognise 35-hour training delivered by **authorised R.E.P.s** or GAC-accredited programmes. Globally, live training must come from an ATP.
- **Effect:** an independent trainer can no longer sell the 35-hour certificate directly. That part of the funnel is controlled by licensed providers. Anyone new has to work with an R.E.P. or compete elsewhere in the funnel.

## 3. Where AI helps along the candidate journey

| Stage | Pain point | What AI can do | Regulated? | Commodity? |
|---|---|---|---|---|
| 1. Eligibility and application | Writing experience descriptions in PMI terms; audit anxiety | Help candidates put their **real** experience into ECO language and run an audit-readiness check | No (integrity line: never invent experience) | Partly: ChatGPT already does this |
| 2. 35 contact hours | Must be an R.E.P. | Blended or flipped delivery inside an R.E.P. programme | **Yes** | n/a |
| 3. Learning the "PMI mindset" | The hard part is situational judgement, not memorising: why "talk to the stakeholder" beats "escalate" | A Socratic tutor that questions the candidate's reasoning instead of giving the answer | No | Answer-giving bots are a commodity; well-designed tutors are not |
| 4. Practice items | New ECO item types; old banks out of date | Generate scenario, exhibit and case items tagged to ECO tasks and enablers, then have humans calibrate them | No (but no recalled real exam items) | "AI题库" is now a standard bundle feature |
| 5. Diagnosis and readiness | Unsure whether they're ready | Adaptive item routing, weakness diagnosis, a readiness score | No | Gap: PMI Study Hall has no adaptive routing and no unified readiness signal |
| 6. Case simulation | The new 26% Business Environment weight needs judgement practice | AI role-played stakeholders, sponsors and regulators in a running project case | No | **Rare.** This fits your case-teaching strength |
| 7. After certification | 60 PDUs every 3 years; AI in PM | AI-delivered PDU programmes; AI-for-PM content (PMI now runs CPMAI) | Light | Moderate |

### Evidence that design decides the outcome
- **Kestin et al., *Scientific Reports* 2025 (Harvard RCT):** a tutor built on teaching principles produced **more than twice the learning gains** of in-class active learning, in less time.
- **Bastani et al., *PNAS* 2025:** students given unrestricted GPT-4 access did better during practice but **~17% worse** once access was removed. A tutor with guardrails (hints, no answers) mostly avoided that harm.
- **Implication:** an "AI tutor" that hands out answers can *lower* pass rates. The value is in the teaching design (guardrails, retrieval practice, reasoning about why an answer is right), not in the model.

## 4. Competitive landscape

- **Crowded and price-driven.** Bundles at **¥1,900–2,580** include the 35-hour certificate, live classes, recordings, an "AI question bank", mock exams, free retakes and PDUs (e.g. 优培东方). Big names include 光环国际, 希赛, 威班, 清晖, 慧翔 and 环球网校.
- **Pass-rate claims are inflated** (98.7% first-attempt claims, against an industry estimate of about 70–75%). Buyers are sceptical.
- **PMI competes in its own market:** PMI Infinity (AI assistant), Study Hall ($59–79 per quarter), an official practice exam, and a free PMBOK 8 for members.
- **General-purpose LLMs are free** and candidates already use them to explain questions and rewrite applications.
- **Conclusion:** "an AI question bank" or "an AI tutor" on its own is not a differentiator.

## 5. Frank assessment for you

**Fit with your stated direction: mixed.** You've said no more certification-specific training (ITIL/CISA/TOGAF). A B2C PMP cram course is that same business with a lower price and a heavier marketing load, and you'd be up against licensed R.E.P.s at ¥2,000 per student. **As a solo B2C business, I would not pursue it.**

**Where it does fit ("AI as the way training is delivered"):**

1. **B2B: an AI exam-prep engine and method for R.E.P.s (time-sensitive).** Every R.E.P. has to rebuild its bank for the 5 Dec sitting and the sittings after it. You bring three things they rarely have together: PM depth (NLC/Umicore), industrial-grade item QA experience (Huawei item specs: type ratios, difficulty mix, scope bans) and AI pipeline skills. You'd sell the *process*: ECO-tagged item generation, human calibration and adaptive diagnostics. You'd avoid the licensing question and have a clear buyer.
2. **Enterprise cohorts.** About two-thirds of candidates work in IT or manufacturing, and many employers pay for PMP. An AI-augmented cohort programme (partner R.E.P. for the 35 hours; your AI case simulation plus diagnostics) is enterprise training, which fits your stated wish for a broader client base.
3. **PMP as a proof of concept for AI-delivered case teaching.** Pass/fail is an unusually clean outcome measure. A case simulation built on CAT-X-style design would test the thing you care about (cases at scale without small, fully engaged classes) with measurable results. Once proven, the engine can move to other exam-based certifications.

**Risks to manage**
- **PMI IP:** PMBOK and ECO text and trademarks, R.E.P. licence terms.
- **Exam security:** never use recalled real items. That breaches the PMI candidate agreement and damages any partner R.E.P.
- **Hallucination and language:** the Chinese PMP exam is a translation, so AI-generated Chinese items need bilingual expert review. This is a strength for you, and a real failure point for most competitors.
- **Integrity:** AI help with applications must stop at wording real experience. PMI audits applications.
- **Pedagogy:** unguarded AI can lower real exam performance (Bastani). Build tutor behaviour, not answer behaviour.

## 6. Suggested next step
Before building anything, check option 1 with 2–3 mid-sized R.E.P.s: how they are rebuilding banks for the new ECO, what that costs them, and whether they'd pay for an AI-assisted item pipeline or a case-simulation module. If the answer is yes, prototype on a single domain (Business Environment, 26%) as a demo.

---

## Sources
- [PMI China: 2026 PMP® upgrade](https://www.pmichina.org/certification/project-management-pmp/new-exam)
- [PMI: New PMP Examination Content Outline 2026 (PDF)](https://www.pmi.org/-/media/pmi/documents/public/pdf/certifications/new-pmp-examination-content-outline-2026.pdf?rev=af7ae1c6006f43009fee4f613a350f9b)
- [中国教育在线: December 2026 PMP exam date, new 8th-edition syllabus](https://www.eol.cn/kaoshi/zc/pmp/202607/t20260720_2757803.shtml)
- [环球网校: 2023 China PMP candidate numbers and industry mix](https://www.hqwx.com/pmp-kaoshi/news/17320027315519.html)
- [希赛网: historical China PMP numbers (2017)](https://www.educity.cn/pmp/1821254.html)
- [Pocket Prep: Is AI actually on the PMP exam?](https://www.pocketprep.com/posts/is-ai-actually-on-the-pmp-exam-what-the-2026-outline-really-says/)
- [长威: three changes to the 2026 PMP exam](https://www.changeway.com.cn/question/9281.html)
- [Spoclearn: PMI 2026 PMP training rule](https://www.spoclearn.com/blog/pmi-2026-pmp-training-update/)
- [IMT: PMI to require 35 contact hours from ATPs](https://www.imt-pm.com/pmi-to-require-35-contact-hours-from-authorized-training-partners-atp-for-pmp-exam-applications/)
- [MyPrepPilot: PMI's official PMP prep 2026, what's in and missing](https://mypreppilot.com/pmp/learn/pmi-official-pmp-prep-2026)
- [PMI Infinity](https://www.pmi.org/infinity)
- [中华网: 2026 PMP training provider pitfalls guide](https://m.tech.china.com/redian/2026/0817/082026_1942092.html)
- [HAU: How PMP candidates use AI](https://www.hau.gr/en-us/training/news/2025/12/how-pmp-candidates-use-ai-pmp-prep)
- [Kestin et al. 2025, AI tutoring outperforms in-class active learning (Scientific Reports)](https://www.nature.com/articles/s41598-025-97652-6)
- [Bastani et al. 2025, Generative AI without guardrails can harm learning (PNAS)](https://www.pnas.org/doi/10.1073/pnas.2422633122)
- [PMI China: renewal requirements](https://pmichina.org/requirements/index.jhtml)
