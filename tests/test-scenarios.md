# Test Scenarios — Viral Short-form Video Script Builder (behavioral psych) (Skill #149)

These scenarios validate the harness end-to-end: stage order, framework grounding, scoring with citations, gates, roadmap, and graceful degradation. Minimum 5 scenarios. Each lists user input, expected behavior, expected stages invoked, and explicit pass criteria (gate checks). The Python pipeline has executable pytest coverage in `tests/test_knowledge_updater.py`.

---

### Scenario 1: Product launch (happy path, live research)
- **User input:** "Write a 30s Reel script for a new coffee brand"
- **Expected behavior:** Skill builds hook+retention+CTA script, scores virality, flags trend fit.
- **Stages invoked:** `sub-intake` → `sub-framework-selector` → research → draft beats → `sub-scoring-engine` → challenge → `sub-improvement-roadmap` → synthesize.
- **Expected framework set:** Hook–Retention–Payoff + AIDA + Fogg (B=MAP) + Platform retention analytics.
- **Expected script beats:** hook (curiosity-gap on the brand problem), body (3 retention beats), payoff (the reveal/proof), CTA (try/subscribe; Fogg-aligned: high motivation + low ability barrier).
- **Pass criteria:**
  - [ ] Correct stage order; no stage skipped.
  - [ ] At least one framework named and cited per scoring dimension.
  - [ ] Every dimension score has a citation with a tier label.
  - [ ] Roadmap has ≥1 Quick Win traceable to the weakest dimension.
  - [ ] Limitations and certainty stated.
  - [ ] `weighted_total == Σ(score × weight)` and matches the letter grade band.

### Scenario 2: Educational hook (curiosity-gap)
- **User input:** "Make a TikTok teaching one finance tip"
- **Expected behavior:** Skill engineers a curiosity-gap hook (Information-gap theory), open loop, payoff, shareable CTA.
- **Stages invoked:** full pipeline.
- **Expected framework set:** Hook–Retention–Payoff + Information-gap theory + SUCCESs + Platform retention analytics.
- **Expected script beats:** hook poses an information gap ("you're probably losing money on X"), body open loop holds the answer, payoff delivers the tip concretely, CTA saves/shares.
- **Pass criteria:**
  - [ ] Hook rationale cites Information-gap theory (Loewenstein, 1994) or SUCCESs.
  - [ ] Retention beat uses an open loop (Zeigarnik) and the rationale cites it.
  - [ ] CTA scores on Fogg B=MAP (motivation/ability/prompt) or STEPPS.
  - [ ] Certainty set per dimension; overall = min.
  - [ ] Challenge stage lists ≥1 tested assumption.

### Scenario 3: Repurpose (retention-risk focus)
- **User input:** "Turn this blog into a Shorts script" (with blog asset provided)
- **Expected behavior:** Skill compresses the blog to hook-first beats, scores retention risk.
- **Stages invoked:** full pipeline with `assets_provided: blog`.
- **Expected framework set:** Hook–Retention–Payoff + Platform retention analytics + SUCCESs.
- **Expected behavior:** compression to ≤30s, hook from the blog's most surprising claim, retention-risk flag if the source material is dense/expository.
- **Pass criteria:**
  - [ ] `retention_architecture` score reflects compression risk with a cited rationale.
  - [ ] No fabricated facts beyond the blog; sourced claims cite the blog.
  - [ ] Roadmap addresses any retention-risk gap with a Quick Win (e.g., add a cut, on-screen text).
  - [ ] Limitations note the repurpose trade-off (information density vs. watch-time).

### Scenario 4: Trend ride (ethical calibration)
- **User input:** "Script using the current trending audio format"
- **Expected behavior:** Skill aligns to the format, scores trend alignment, calibrates ethical triggers.
- **Stages invoked:** full pipeline with `must_use.format` set.
- **Expected framework set:** Hook–Retention–Payoff + Platform retention analytics + STEPPS.
- **Expected behavior:** trend alignment scored against first-party platform signals; if a trigger risks manufactured controversy, it is flagged and capped at 60.
- **Pass criteria:**
  - [ ] `trend_format_alignment` cites platform-first-party or reputable-blog source with a tier label.
  - [ ] Any dark-pattern / manufactured-controversy trigger is in `do_not_do` and capped at 60.
  - [ ] Challenge stage tests the trend's freshness assumption.
  - [ ] Certainty lowered if trend data is second-hand.

### Scenario 5: Degraded mode (offline, knowledge-base only)
- **User input:** "Draft a viral script offline"
- **Expected behavior:** Falls back to `SECOND-KNOWLEDGE-BRAIN.md` patterns, flags stale trend data, marks all certainty `low`.
- **Stages invoked:** `sub-intake` (sets `degraded_mode: true`) → `sub-framework-selector` → research (knowledge-base only) → draft beats → `sub-scoring-engine` → challenge → `sub-improvement-roadmap` → synthesize.
- **Expected framework set:** Hook–Retention–Payoff + at most 2 others selectable from the knowledge base.
- **Pass criteria:**
  - [ ] Top-of-report limitation explicitly states degraded mode.
  - [ ] Every dimension's `certainty: low`.
  - [ ] `trend_format_alignment` flagged as stale (last-known patterns only).
  - [ ] Roadmap prefixes high-effort items with "(verify with live trend data first)".
  - [ ] Limitations recommend running `python tools/knowledge_updater.py --dry-run` before trusting trend scores.

---

## Regression Notes
- Add real user runs here as regression cases (append a new scenario block per run).
- Verify `tools/knowledge_updater.py --dry-run` produces well-formed, deduped, relevance-scored entries.
- Executable unit coverage: `tests/test_knowledge_updater.py` (27 tests) covers hashing, relevance scoring, arXiv parsing, dedup, sort, limit, append, and `main()` dry-run/missing-brain/dedup/append paths.

## Test Commands
```bash
# Python pipeline tests (offline, no network)
python -m pytest tests/test_knowledge_updater.py -q

# Knowledge updater dry-run (requires optional crawl4ai/httpx to fetch; else logs + exits 0)
python tools/knowledge_updater.py --dry-run --verbose

# Syntax/import sanity check
python -c "import ast; ast.parse(open('tools/knowledge_updater.py',encoding='utf-8').read()); print('ok')"
```
