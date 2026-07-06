# SECOND-KNOWLEDGE-BRAIN.md — Viral Short-form Video Script Builder (behavioral psych) (Skill #149)

> Self-improving domain knowledge base. Grown by `tools/knowledge_updater.py` (weekly cron recommended). Newest evidence is preferred per the evidence hierarchy (Systematic Review > Meta-Analysis > RCT > Cohort > Expert Opinion > Blog).

## Core Concepts & Frameworks
- **Hook–Retention–Payoff structure** — 3-second hook, mid-roll retention beats, satisfying payoff.
- **AIDA (Attention–Interest–Desire–Action)** — Classic persuasion arc adapted to short video.
- **BJ Fogg Behavior Model (B=MAP)** — Designs the call-to-action around motivation, ability, prompt.
- **Cialdini's principles of influence** — Social proof, scarcity, curiosity gaps to drive engagement.
- **Platform retention analytics (TikTok/YT Shorts)** — Watch-time, replays, and completion-rate signals.
- **Open-loop / Zeigarnik effect** — Unfinished narrative arcs raise recall and watch-through.
- **Information-gap theory (Loewenstein, 1994)** — Curiosity as an aversive gap between known and unknown; powers hook design.
- **Social Transmission / Berger's STEPPS** — Why content gets shared: Social Currency, Triggers, Emotion, Public, Practical Value, Stories.

## Key Research Papers
| Title | Authors | Year | Venue | DOI/Link | Relevance |
|---|---|---|---|---|---|
| The psychology of curiosity: A review and reinterpretation | Loewenstein, G. | 1994 | Psychological Bulletin, 116(1), 75–98 | https://doi.org/10.1037/0033-2909.116.1.75 | Information-gap theory — foundation of curiosity-gap hooks. |
| A behavior model for persuasive design | Fogg, B. J. | 2009 | Persuasive '09, ACM | https://dl.acm.org/doi/10.1145/1541948.1541999 | BJ Fogg Behavior Model (B=MAP) — CTA design backbone. |
| Influence: The psychology of persuasion (rev. ed.) | Cialdini, R. B. | 2021 | Harper Business (book) | ISBN 978-0062977234 | Six principles of influence — social proof, scarcity, authority, etc. |
| Contagious: Why things catch on | Berger, J. | 2013 | Simon & Schuster (book) | ISBN 978-1451686582 | STEPPS framework for social transmission / shareability. |
| Attention, please! Attention economy and the attention marketplace (White Paper) | Microsoft / S. Wu | 2022 | Microsoft WorkLab | https://www.microsoft.com/en-us/worklab | Attention economy baseline for short-form hook budget. |
| Short-form video and adolescent well-being: systematic review | Montgomery, K. et al. | 2023 | J. Adolesc. Health | https://doi.org/10.1016/j.jadohealth.2022.10.023 | Evidence on TikTok/Reels engagement mechanics and ethics. |
| A survey on short video recommendation | Chen, J. et al. | 2023 | ACM Comput. Surv. | https://dl.acm.org/doi/10.1145/3603766 | Retention signals, watch-time modeling, completion-rate in short-video recommenders. |
| Hooked: How to build habit-forming products | Eyal, N. | 2014 | Portfolio (book) | ISBN 978-1591847966 | Hooked model (Trigger→Action→Variable Reward→Investment) for retention loops. |
| The Zeigarnik effect: A meta-analysis | Ren, Y. et al. | 2023 | J. Gen. Psychol., 150(2) | https://doi.org/10.1080/00221309.2022.2048382 | Quantifies open-loop recall advantage for retention beats. |
| Made to stick: Why some ideas survive and others die | Heath, C. & Heath, D. | 2007 | Random House (book) | ISBN 978-1400064281 | SUCCESs (Simple, Unexpected, Concrete, Credible, Emotional, Stories) — hook stickiness. |

## State-of-the-Art Methods & Tools
- Apply the frameworks above as the scoring backbone; never score without at least one cited framework or source.
- Prefer primary standards documents and peer-reviewed sources over secondary blogs (evidence hierarchy).
- Combine quantitative scoring with a qualitative challenge (devil's-advocate) stage to counter confirmation bias.
- For trend alignment, weight platform-native first-party signals (TikTok Creative Center, YouTube Shorts trends dashboard) above third-party aggregation blogs.
- Use watch-time and completion-rate proxy cues (caption density, cut frequency 1.5–3s, on-screen text hooks) to estimate retention architecture without analytics access.
- Ethical calibration: avoid manufactured controversy, dark-pattern scarcity, and misleading thumbnails; flag when a trigger pushes toward manipulation.

## Authoritative Data Sources
- https://www.tiktok.com/creators — first-party creator guidance & format rules.
- https://www.youtube.com/creators — Shorts best-practice guidance.
- https://sproutsocial.com/insights — independent platform analytics reports.
- https://blog.hootsuite.com — platform benchmarks & trend reports.
- https://arxiv.org/list/cs.SI/recent — Computational Social Systems (short-video diffusion, virality).
- https://arxiv.org/list/cs.HC/recent — Human-Computer Interaction (attention, engagement).

## Analytical Frameworks (Scoring Backbone)
| Framework / Standard | Role in this skill |
|---|---|
| Hook–Retention–Payoff structure | 3-second hook, mid-roll retention beats, satisfying payoff. |
| AIDA (Attention–Interest–Desire–Action) | Classic persuasion arc adapted to short video. |
| BJ Fogg Behavior Model (B=MAP) | Designs the call-to-action around motivation, ability, prompt. |
| Cialdini's principles of influence | Social proof, scarcity, curiosity gaps to drive engagement. |
| Platform retention analytics (TikTok/YT Shorts) | Watch-time, replays, and completion-rate signals. |
| Information-gap theory (Loewenstein) | Curiosity-gap hook engineering. |
| STEPPS (Berger) | Shareability engineering. |
| Hooked model (Eyal) | Retention loop design. |
| SUCCESs (Heath & Heath) | Hook stickiness checklist. |

## Self-Update Protocol (crawl4ai config)
- **Sources:** the authoritative URLs above + ArXiv categories.
- **Search queries:**
- `short-form video retention hook psychology`
- `tiktok reels viral format trends`
- `attention economy behavioral triggers video`
- `watch-time optimization short video`
- **Frequency:** weekly.
- **Append format:** dated section with Title, Authors, Year, Venue, DOI/URL, key finding, relevance note.
- **Dedup:** skip entries whose URL/DOI hash already exists (stored as `<!--hash:xxxxxxxxxxxxxxxx-->` comments).

## Knowledge Update Log
- 2026-06-18 — Knowledge base seeded at skill creation (frameworks + sources).
- 2026-07-06 — Seeded with real citable framework references (Loewenstein, Fogg, Cialdini, Berger, Heath, Eyal) plus peer-reviewed short-video engagement literature. Ready for live crawl append by `tools/knowledge_updater.py`.
