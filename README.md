# Viral Short-form Video Script Builder (behavioral psych)

**Slug:** `viral-video-script-builder` · **Cluster:** `marketing-content-branding` · **Status:** Built (v1, production-grade)

Builds high-virality short-form video scripts (TikTok / Reels / Shorts) grounded in attention psychology and real-time trend data. The skill runs a research-first, framework-grounded harness that scores a script against named world-renowned methodologies and returns a prioritized improvement roadmap, while continuously updating its own knowledge base.

> This is a Claude "skill" — a markdown-driven multi-stage agent harness with supporting Python tooling. No model training or external services are required to run it; the harness orchestrates Claude sub-skills plus optional live web research.

## Why
Most short-form scripts fail in the first 3 seconds and lose retention because they ignore attention psychology, pacing, and platform-native trends. This skill engineers scripts around proven behavioral hooks and current formats, then scores virality potential — and refuses to engineer virality via dark patterns.

## Repository layout
```
viral-video-script-builder/
├── CLAUDE.md                          # Skill manifest + active tasks
├── PROJECT-detail.md                  # Full technical spec
├── PROJECT-DEVELOPMENT-PHASE-TRACKING.md
├── SECOND-KNOWLEDGE-BRAIN.md          # Self-improving knowledge base
├── README.md                          # This file
├── skills/
│   ├── main.md                        # Harness entry point (8-stage flow)
│   ├── sub-intake.md                  # Intake & Context Gathering
│   ├── sub-framework-selector.md      # Evaluation Framework Selector
│   ├── sub-scoring-engine.md          # Scoring Engine
│   └── sub-improvement-roadmap.md      # Improvement Roadmap
├── tests/
│   ├── test-scenarios.md              # 5 E2E scenarios (incl. degraded mode)
│   └── test_knowledge_updater.py      # 27 offline pytest tests
└── tools/
    ├── knowledge_updater.py            # crawl4ai/httpx pipeline (graceful degradation)
    ├── requirements.txt
    └── README.md
```

## Harness flow
`sub-intake` → `sub-framework-selector` → research (WebSearch/WebFetch + SECOND-KNOWLEDGE-BRAIN) → draft beats → `sub-scoring-engine` → challenge → `sub-improvement-roadmap` → synthesize + Quality Gates.

Each stage returns a structured result consumed by the next; a stage that fails its Quality Gate halts the harness rather than emitting a degraded result (except where the degraded-mode protocol explicitly authorizes continuation).

## Frameworks (world-renowned, citable)
Hook–Retention–Payoff · AIDA · BJ Fogg Behavior Model (B=MAP) · Cialdini's principles · Platform retention analytics · Information-gap theory (Loewenstein) · STEPPS (Berger) · Hooked model (Eyal) · SUCCESs (Heath & Heath).

## Scoring model
| Dimension | Weight |
|---|---|
| Hook strength (first 3s) | 30% |
| Retention architecture | 25% |
| Psychological triggers | 20% |
| Trend & format alignment | 15% |
| CTA & shareability | 10% |

Overall: A 90+, B 75–89, C 60–74, D <60. Dark-pattern triggers are capped at 60 and listed in `do_not_do`.

## Knowledge pipeline
`tools/knowledge_updater.py` grows `SECOND-KNOWLEDGE-BRAIN.md` weekly:
```bash
pip install -r tools/requirements.txt
python tools/knowledge_updater.py            # live crawl + append
python tools/knowledge_updater.py --dry-run   # preview, no write
python tools/knowledge_updater.py --limit 5  # cap appended entries
```
`crawl4ai`/`httpx` are optional; if absent the tool logs and exits 0 (the skill keeps working off the existing brain).

## Tests
```bash
python -m pytest tests/test_knowledge_updater.py -q   # 27 offline tests
```

## Usage in a Claude session
Point Claude at `skills/main.md` (or `CLAUDE.md`). Example prompts:
- "Write a 30s Reel script for a new coffee brand"
- "Make a TikTok teaching one finance tip"
- "Turn this blog into a Shorts script"
- "Script using the current trending audio format"
- "Draft a viral script offline" (triggers degraded mode)

## Cross-skill reuse (cluster: marketing-content-branding)
The sub-skills are written as reusable stages:
- `sub-scoring-engine` — reuse its citation-tiered rubric pattern for any scored deliverable.
- `sub-improvement-roadmap` — reuse its impact/effort prioritization + `do_not_do` pattern for any recommendation output.
- `sub-intake` — reusable structured-brief intake with capped clarifying questions.
See `CLAUDE.md` → "Reusable Sub-Skills" for the composition contract.

## Quality Gates (must pass before final output)
- Every dimension score cites a source or framework, with a tier label.
- Challenge stage completed; assumptions tested; risks listed.
- Roadmap prioritized (impact ÷ effort) and traceable to a dimension/finding.
- Every ethical/dark-pattern risk has a `do_not_do` entry.
- Limitations and per-dimension certainty stated explicitly.
- Degraded mode → top-of-report limitation + `certainty: low` on every dimension.

## License
Open-source ready. See repository LICENSE when published.
