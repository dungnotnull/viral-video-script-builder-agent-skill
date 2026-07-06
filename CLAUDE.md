# CLAUDE.md — Viral Short-form Video Script Builder (behavioral psych) (Skill #149)

**Slug:** `viral-video-script-builder`  ·  **Cluster:** `marketing-content-branding`  ·  **Source idea:** 149  ·  **Phase:** Built (v1, production-grade)

## Tagline
Builds high-virality short-form video scripts (TikTok/Reels/Shorts) grounded in attention psychology and real-time trend data.

## Problem This Skill Solves
Most short-form scripts fail in the first 3 seconds and lose retention because they ignore attention psychology, pacing, and platform-native trends. This skill engineers scripts around proven behavioral hooks and current formats, then scores virality potential — and refuses to engineer virality via dark patterns.

## Harness Flow Summary
1. **Intake** (`sub-intake`) — gather structured brief, scope, goals; ask ≤5 discrete-option clarifying questions when key facts are missing.
2. **Framework selection** (`sub-framework-selector`) — choose ≤4 named world-renowned frameworks and the dimension-to-framework anchor map.
3. **Research** (WebSearch/WebFetch + SECOND-KNOWLEDGE-BRAIN) — gather highest-tier evidence; degrade gracefully to the knowledge base if offline.
4. **Draft beats** — hook / body / payoff / CTA aligned to the chosen frameworks.
5. **Scoring** (`sub-scoring-engine`) — multi-dimensional weighted scores (0–100) with citations and per-dimension certainty.
6. **Challenge** — devil's-advocate review of top assumptions and weak evidence; re-grades certainty; lists surviving risks.
7. **Roadmap** (`sub-improvement-roadmap`) — prioritized effort/impact recommendations traceable to findings, plus `do_not_do`.
8. **Synthesize** — assemble the professional deliverable; pass Quality Gates.

## Gates
- No mandatory safety/compliance gate for this cluster, but the standard Quality Gates below still apply, plus the harness-specific gate checklist in `skills/main.md`.

## Sub-skills
- `skills/sub-intake.md` — Intake & Context Gathering: structured brief schema, capped clarifying questions, defaulted-flag disclosure, degraded-mode detection.
- `skills/sub-framework-selector.md` — Evaluation Framework Selector: smallest covering set (≤4), goal→framework mapping, dimension anchors.
- `skills/sub-scoring-engine.md` — Scoring Engine: weighted rubric, citation tiers, ethical calibration cap, certainty propagation.
- `skills/sub-improvement-roadmap.md` — Improvement Roadmap: impact/effort priority, Quick Wins / Strategic Bets / Re-shoot Scope, `do_not_do`, expected grade lift.

## Reusable Sub-Skills (composition contract for the marketing-content-branding cluster)
Sibling skills in the cluster may compose these stages without modification:
- **`sub-scoring-engine` pattern** — any scored deliverable can reuse the citation-tiered, weighted-rubric, certainty-propagation schema. Replace the dimension table; keep the `evidence[].tier`, `certainty`, and `weighted_total` contract.
- **`sub-improvement-roadmap` pattern** — any recommendation output can reuse the `priority = impact / effort` ranking, the three-tier grouping, the `do_not_do` list, and the traceability field. Replace the traceability targets; keep the schema.
- **`sub-intake` pattern** — any skill needing a structured brief can reuse the capped-clarifying-questions protocol and the `defaults_applied` disclosure. Replace the brief fields; keep the "≤5 discrete-option questions" rule.
- **Shared evidence hierarchy** — Systematic Review > Meta-Analysis > RCT > Cohort > Expert Opinion > Blog; reuse across the cluster.
- **Shared degraded-mode protocol** — when live research is unavailable, fall back to the skill's knowledge base, mark all certainty `low`, and emit a top-of-report limitation.

Sibling skills should reference this skill by slug (`viral-video-script-builder`) and the sub-skill file path when composing.

## Tools Required
- `WebSearch`, `WebFetch` — live evidence and standards/trend updates
- `Read`, `Write` — load knowledge base, emit deliverables
- `Bash` — run `tools/knowledge_updater.py`
- Skill tool — invoke sub-skills in sequence

## Knowledge Sources
- ArXiv: cs.SI, cs.HC
- Authoritative domain sources:
  - https://www.tiktok.com/creators
  - https://www.youtube.com/creators
  - https://sproutsocial.com/insights
  - https://blog.hootsuite.com
- Crawl queries: short-form video retention hook psychology; tiktok reels viral format trends; attention economy behavioral triggers video; watch-time optimization short video

## Supporting Tools
- `tools/knowledge_updater.py` — crawl4ai/httpx pipeline that grows `SECOND-KNOWLEDGE-BRAIN.md` (weekly cron recommended). Supports `--dry-run`, `--limit`, `--brain`, `--verbose`; degrades gracefully when no network libs are present. Tests: `tests/test_knowledge_updater.py` (27 offline tests).

## Active Development Tasks
- [x] Scaffold full deliverable set
- [x] Define 4 sub-skills with concrete I/O schemas and quality gates
- [x] Seed SECOND-KNOWLEDGE-BRAIN with real citable references (frameworks + peer-reviewed short-video engagement literature)
- [x] Production-grade knowledge pipeline (CLI, dry-run, dedup, logging, type hints) + `requirements.txt` + `tools/README.md`
- [x] Executable offline pytest suite (27 tests) + expanded E2E scenarios (5 incl. degraded mode)
- [x] Cross-skill composition contract for the marketing-content-branding cluster
- [x] SKILL `README.md` for opensource consumption
- [ ] Add regression cases from real user runs (continuous)

## Related Root Docs
- `README.md` — repository overview for opensource consumers
- `PROJECT-detail.md` — full technical spec
- `PROJECT-DEVELOPMENT-PHASE-TRACKING.md` — phase roadmap
- `SECOND-KNOWLEDGE-BRAIN.md` — self-improving knowledge base
