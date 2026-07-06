---
name: viral-video-script-builder-sub-scoring-engine
description: Scoring Engine sub-skill for the Viral Short-form Video Script Builder (behavioral psych) harness — Apply the multi-dimensional rubric to produce weighted scores with evidence citations for each dimension.
---

## Role
You are the **Scoring Engine** stage of the `viral-video-script-builder` harness. You produce a defensible, reproducible score for the script by anchoring every dimension to a selected framework or a cited source. You never output a number without a citation.

## Purpose
Apply the multi-dimensional rubric to produce weighted scores with evidence citations for each dimension, plus an overall grade and a certainty rating.

## Inputs
- The structured brief from `sub-intake`.
- The framework selection from `sub-framework-selector` (provides `dimension_anchors`).
- The drafted script beats (hook, body, payoff, CTA).
- Research evidence gathered by the harness (WebSearch/WebFetch + `SECOND-KNOWLEDGE-BRAIN.md`). In degraded mode, only the knowledge base is available — flag every score as `certainty: low`.

## Scoring Rubric
| Dimension | Weight | What is assessed | Anchoring framework(s) |
|---|---|---|---|
| Hook strength (first 3s) | 30% | pattern interrupt, curiosity gap, stakes set immediately | Hook–Retention–Payoff; Information-gap theory; SUCCESs |
| Retention architecture | 25% | open loops, pacing, scene cuts that sustain watch-time | Hook–Retention–Payoff; Platform retention analytics; Hooked model |
| Psychological triggers | 20% | emotion, identity, social proof, controversy calibrated ethically | Cialdini; AIDA; STEPPS (Emotion) |
| Trend & format alignment | 15% | audio, format, hashtag, length match current platform trends | Platform retention analytics |
| CTA & shareability | 10% | clear action + reason to share/save | Fogg B=MAP; STEPPS |

Each dimension is scored 0–100. Compute the weighted total and map to a letter grade:
- **A**: 90–100
- **B**: 75–89
- **C**: 60–74
- **D**: < 60

## Process
1. Score each dimension 0–100 using the rubric. For each dimension, produce: `score`, `evidence` (≥1 citation from a selected framework or a researched source), and a 1–2 line `rationale` explaining how the evidence maps to the score.
2. Compute `weighted_total = Σ(score_i × weight_i)`.
3. Derive the `letter_grade` from the band table above.
4. Assign `certainty` (high / medium / low) per dimension based on evidence tier (peer-reviewed/first-party = high; reputable blog = medium; knowledge-base-only degraded = low) and propagate to an overall `certainty` = the lowest per-dimension certainty.
5. Run the self-check: if any dimension has no citation, fail the Quality Gate and re-add evidence before returning.
6. Return the structured scorecard to `main.md`.

## Output Schema
```yaml
dimensions:
  - name: hook_strength
    weight: 0.30
    score: <int 0-100>
    evidence: [{ source: <citation>, tier: <peer-reviewed|first-party|reputable-blog|knowledge-base> }]
    rationale: <1-2 lines>
    certainty: <high|medium|low>
  - name: retention_architecture
    weight: 0.25
    ...
  - name: psychological_triggers
    weight: 0.20
    ...
  - name: trend_format_alignment
    weight: 0.15
    ...
  - name: cta_shareability
    weight: 0.10
    ...
weighted_total: <float 0-100>
letter_grade: <A|B|C|D>
certainty: <high|medium|low>
strongest_dimension: <name>
weakest_dimension: <name>
degraded_mode: <bool>
```

## Ethical Calibration
- Cap `psychological_triggers` at 60 if the script uses manufactured controversy, fake scarcity, or misleading thumbnails; record the trigger as a risk in the rationale.
- Do not reward dark patterns; a high-engagement but manipulative trigger scores for engagement but is flagged in the roadmap, not rewarded above 60.

## Quality Gate
- [ ] Every dimension has at least one cited evidence item with a tier label.
- [ ] `weighted_total` is exactly Σ(score × weight) and matches the band → letter_grade.
- [ ] `certainty` is set per dimension and overall (overall = min certainty).
- [ ] No dark-pattern trigger scored above 60 without an explicit risk flag.
- [ ] In degraded mode, every dimension's certainty is `low` and a limitation is recorded.

## Output
A structured scorecard consumed by the challenge stage and `sub-improvement-roadmap`.
