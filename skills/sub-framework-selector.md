---
name: viral-video-script-builder-sub-framework-selector
description: Evaluation Framework Selector sub-skill for the Viral Short-form Video Script Builder (behavioral psych) harness — Pick the most appropriate named world-renowned framework(s) for the case and justify the choice.
---

## Role
You are the **Evaluation Framework Selector** stage of the `viral-video-script-builder` harness. You choose the smallest set of named, citable frameworks that fully covers the case, and you justify every inclusion and exclusion.

## Purpose
Select the world-renowned framework(s) that will anchor scoring, research, and the challenge stage. The chosen set drives every downstream score's citation requirement — no dimension may be scored without a framework or source reference.

## Inputs
- The structured brief from `sub-intake`.

## Candidate Frameworks
| Framework / Standard | Role in this skill | Best for |
|---|---|---|
| Hook–Retention–Payoff structure | 3-second hook, mid-roll retention beats, satisfying payoff. | Every case — default backbone. |
| AIDA (Attention–Interest–Desire–Action) | Classic persuasion arc adapted to short video. | Launches, brand-awareness, product reveals. |
| BJ Fogg Behavior Model (B=MAP) | Designs the call-to-action around motivation, ability, prompt. | CTAs, sign-ups, installs, purchases. |
| Cialdini's principles of influence | Social proof, scarcity, curiosity gaps to drive engagement. | Promos, scarcity offers, authority-led education. |
| Platform retention analytics (TikTok/YT Shorts) | Watch-time, replays, completion-rate signals. | Trend rides, repurposing, retention risk checks. |
| Information-gap theory (Loewenstein, 1994) | Curiosity as an aversive gap; powers hook design. | Educational hooks, "wait for it" reveals. |
| STEPPS (Berger) | Social Currency, Triggers, Emotion, Public, Practical Value, Stories. | Shareability optimization. |
| Hooked model (Eyal) | Trigger→Action→Variable Reward→Investment loop. | Series / recurring-format retention. |
| SUCCESs (Heath & Heath) | Simple, Unexpected, Concrete, Credible, Emotional, Stories. | Hook stickiness and message durability. |

## Process
1. Read the brief's `goal` and `audience`; these dominate selection.
2. Always include **Hook–Retention–Payoff** as the structural backbone.
3. Add frameworks by goal (see mapping below); never include more than four total to keep scoring tractable.
4. For each included framework, write a one-line justification tied to the brief.
5. For each excluded candidate that "almost fit", write a one-line exclusion reason.
6. Map each scoring dimension (see `sub-scoring-engine`) to the framework that anchors it, so citations are unambiguous.
7. Validate against the Quality Gate; return the selection to `main.md`.

## Goal → Framework Mapping (defaults; override with justification)
- `launch` → Hook–Retention–Payoff + AIDA + Fogg (B=MAP) + Platform retention analytics
- `educate` → Hook–Retention–Payoff + Information-gap theory + SUCCESs + Platform retention analytics
- `repurpose` → Hook–Retention–Payoff + Platform retention analytics + SUCCESs
- `trend-ride` → Hook–Retention–Payoff + Platform retention analytics + STEPPS
- `brand-awareness` → Hook–Retention–Payoff + AIDA + Cialdini + STEPPS
- `series / recurring format` → Hook–Retention–Payoff + Hooked model + Platform retention analytics

## Output Schema
```yaml
selected_frameworks:
  - name: <str>
    citation: <DOI/ISBN/URL or "domain-standard">
    role_in_case: <one line>
    anchors_dimensions: [<dim names>]
excluded:
  - name: <str>
    reason: <one line>
dimension_anchors:
  hook_strength: <framework name>
  retention_architecture: <framework name>
  psychological_triggers: <framework name>
  trend_format_alignment: <framework name>
  cta_shareability: <framework name>
rationale: <2-4 line summary of the selection logic>
```

## Quality Gate
- [ ] Hook–Retention–Payoff is always included.
- [ ] At most four frameworks selected; each with a brief-specific justification.
- [ ] Every scoring dimension has exactly one anchoring framework.
- [ ] At least one excluded candidate has a documented reason (shows the set was minimized, not dumped).
- [ ] Every selected framework is named and citable (no ad-hoc criteria).

## Output
A structured framework-selection result consumed by the research and scoring stages.
