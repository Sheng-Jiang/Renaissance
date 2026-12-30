# Renaissance Courseware Repo — Agent Harness (`AGENTS.md`)

> Intentionally concise (`/no-prose` diet). Enforce rules with `scripts/check_repo.py`, not essays.

## Repo Boundaries
- **Active (edit here):** `agent-development-workshop/v2/` (`foundation/`, `architect/`, `real-practice-in-focus/`), `wow-flight-simulator/`, `scripts/check_repo.py`.
- **Legacy / Read-only (do not mutate unless asked):** `module-1`..`module-8`, `agent-development-workshop/v1/`.

## Mandatory Sensors (Run Before Commit)
```bash
python3 scripts/check_repo.py && python3 -m unittest discover -s scripts -p "test_*.py" -v
```
Both must exit `0` — runs `validate_foundation.py`, `validate_kit.py`, exact Chinese Marp slide counts (`53/46/44 = 143`) & stamps, CommonMark-aware link/table checks, CJK-safe confidentiality guard, KaTeX `$` lint, and mutation tests over `scripts/harness_lib.py`.

## Courseware Standards
- Schema & exam ratios: `courseware-kit-schema-v0.2.md` (Single/Multi/T-F `5:2:3`; Intermediate `6:3:1`, Advanced `6:2:2`).
- Tool skins version independently of pedagogical spine (`gcp-foundation-2026.12` / `gcp-agentic-2026.12`).
- Reuse `Poetry / 声律华章` production scars faithfully—never invent corpus sizes, queries, or metrics; verify against `Course-kit/Azure-AI-三天精讲` and `Poetry/archive/2026-09-29-azure-flavor/`.

## Redlines
- Zero confidential client identifiers or raw client documents in public courseware.
- Never modify `Poetry` production (`main` branch).
- Escape literal `$` as `\$` in prose outside code spans.

