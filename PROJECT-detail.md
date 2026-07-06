# PROJECT-detail.md — Viral Short-form Video Script Builder (behavioral psych) (Skill #149)

## Executive Summary
Builds high-virality short-form video scripts (TikTok/Reels/Shorts) grounded in attention psychology and real-time trend data. This skill is a full Claude harness in the **marketing-content-branding** cluster. It runs a research-first, framework-grounded workflow that scores the subject against named world-renowned methodologies and returns a prioritized improvement roadmap, while continuously updating its knowledge base.

## Problem Statement
Most short-form scripts fail in the first 3 seconds and lose retention because they ignore attention psychology, pacing, and platform-native trends. This skill engineers scripts around proven behavioral hooks and current formats, then scores virality potential.

## Target Users & Use Cases
Practitioners, reviewers, and decision-makers who need an expert-grade, evidence-based assessment in this domain. Trigger examples:
1. **Product launch** — User: "Write a 30s Reel script for a new coffee brand" -> Skill builds hook+retention+CTA script, scores virality, flags trend fit.
2. **Educational hook** — User: "Make a TikTok teaching one finance tip" -> Skill engineers curiosity-gap hook, open loop, payoff, shareable CTA.
3. **Repurpose** — User: "Turn this blog into a Shorts script" -> Skill compresses to hook-first beats, scores retention risk.
4. **Trend ride** — User: "Script using the current trending audio format" -> Skill aligns to format, scores trend alignment, ethical triggers.
5. **Degraded mode** — User: "Draft a viral script offline" -> Falls back to SECOND-KNOWLEDGE-BRAIN patterns, flags stale trend data.

## Harness Architecture
```
/viral-video-script-builder (main.md)
   ├── sub-intake .................... Intake & Context Gathering
   ├── sub-framework-selector ........ Evaluation Framework Selector
   ├── sub-scoring-engine ............ Scoring Engine
   ├── sub-improvement-roadmap ....... Improvement Roadmap
   ├── [research] WebSearch/WebFetch + SECOND-KNOWLEDGE-BRAIN
   ├── [challenge] devil's-advocate assumption review
   └── synthesize ................... professional deliverable + quality gates
```

## Full Sub-Skill Catalog
### sub-intake — Intake & Context Gathering
- **Purpose:** Collect the structured inputs, scope, and goals needed to run the analysis; ask clarifying questions when key facts are missing.
- **Inputs:** case context from prior stage.
- **Outputs:** structured result passed to the next stage.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** output is complete, evidence-cited, and consistent with frameworks before proceeding.
### sub-framework-selector — Evaluation Framework Selector
- **Purpose:** Pick the most appropriate named world-renowned framework(s) for the case and justify the choice.
- **Inputs:** case context from prior stage.
- **Outputs:** structured result passed to the next stage.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** output is complete, evidence-cited, and consistent with frameworks before proceeding.
### sub-scoring-engine — Scoring Engine
- **Purpose:** Apply the multi-dimensional rubric to produce weighted scores with evidence citations for each dimension.
- **Inputs:** case context from prior stage.
- **Outputs:** structured result passed to the next stage.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** output is complete, evidence-cited, and consistent with frameworks before proceeding.
### sub-improvement-roadmap — Improvement Roadmap
- **Purpose:** Generate a prioritized, effort/impact-ranked set of recommendations traceable to the scored findings.
- **Inputs:** case context from prior stage.
- **Outputs:** structured result passed to the next stage.
- **Tools:** Read, WebSearch/WebFetch (as needed).
- **Quality gate:** output is complete, evidence-cited, and consistent with frameworks before proceeding.

## Evaluation Frameworks (World-Renowned, Citable)
| Framework / Standard | Role in this skill |
|---|---|
| Hook–Retention–Payoff structure | 3-second hook, mid-roll retention beats, satisfying payoff. |
| AIDA (Attention–Interest–Desire–Action) | Classic persuasion arc adapted to short video. |
| BJ Fogg Behavior Model (B=MAP) | Designs the call-to-action around motivation, ability, prompt. |
| Cialdini's principles of influence | Social proof, scarcity, curiosity gaps to drive engagement. |
| Platform retention analytics (TikTok/YT Shorts) | Watch-time, replays, and completion-rate signals. |

## Scoring Model
| Dimension | Weight | What is assessed |
|---|---|---|
| Hook strength (first 3s) | 30% | pattern interrupt, curiosity gap, stakes set immediately |
| Retention architecture | 25% | open loops, pacing, scene cuts that sustain watch-time |
| Psychological triggers | 20% | emotion, identity, social proof, controversy calibrated ethically |
| Trend & format alignment | 15% | audio, format, hashtag, length match current platform trends |
| CTA & shareability | 10% | clear action + reason to share/save |
Each dimension is scored 0-100 with cited evidence; the weighted total yields an overall grade (A: 90+, B: 75-89, C: 60-74, D: <60).

## Skill File Format Specification
- Frontmatter: `name`, `description`.
- Required sections: Role & Persona, Workflow (Harness Flow), Sub-skills Available, Tools, Output Format, Quality Gates.

## E2E Execution Flow
1. Parse user request; if inputs are insufficient, `sub-intake` asks targeted questions.

3. `sub-framework-selector` picks framework(s) and justifies the choice.
4. Research stage gathers highest-tier evidence (see evidence hierarchy); degrade gracefully to SECOND-KNOWLEDGE-BRAIN if offline.
5. `sub-scoring-engine` scores each dimension with citations.
6. Challenge stage stress-tests conclusions.

8. `sub-improvement-roadmap` produces ranked actions.
9. Synthesize deliverable; run Quality Gates; present.

**Error handling:** missing inputs -> ask; conflicting evidence -> present both and grade certainty; tool failure -> fallback + explicit limitation notice.

## SECOND-KNOWLEDGE-BRAIN Integration
- Sources: https://www.tiktok.com/creators, https://www.youtube.com/creators, https://sproutsocial.com/insights, https://blog.hootsuite.com
- ArXiv categories: cs.SI, cs.HC
- Crawl queries: short-form video retention hook psychology; tiktok reels viral format trends; attention economy behavioral triggers video; watch-time optimization short video
- Append format: dated entries with Title, Authors, Year, Venue, DOI/URL, key finding, relevance.

## Supporting Tools Spec
`tools/knowledge_updater.py`: inputs = source list + queries; outputs = appended SECOND-KNOWLEDGE-BRAIN entries; schedule = weekly cron; dedup by URL/DOI hash.

## Quality Gates (must all pass before final output)
- Every score cites at least one source or the chosen framework.
- Challenge stage completed; key assumptions tested.
- Roadmap items are prioritized by effort and impact and traceable to findings.
- Limitations and evidence certainty are stated explicitly.

## Test Scenarios
1. **Product launch** — User: "Write a 30s Reel script for a new coffee brand" -> Skill builds hook+retention+CTA script, scores virality, flags trend fit.
2. **Educational hook** — User: "Make a TikTok teaching one finance tip" -> Skill engineers curiosity-gap hook, open loop, payoff, shareable CTA.
3. **Repurpose** — User: "Turn this blog into a Shorts script" -> Skill compresses to hook-first beats, scores retention risk.
4. **Trend ride** — User: "Script using the current trending audio format" -> Skill aligns to format, scores trend alignment, ethical triggers.
5. **Degraded mode** — User: "Draft a viral script offline" -> Falls back to SECOND-KNOWLEDGE-BRAIN patterns, flags stale trend data.

## Key Design Decisions
1. Framework-grounded scoring (no ad-hoc criteria).
2. Research-first with graceful degradation to the local knowledge brain.
3. Mandatory challenge stage to counter confirmation bias.
4. standard quality gates enforced before delivery.
5. Self-improving knowledge base via weekly crawl.
