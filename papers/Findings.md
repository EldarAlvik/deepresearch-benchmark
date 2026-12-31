# Who should lead the next StudyHarness review?

**StudyHarness · 31 December 2026**  
Final provider comparison · 37 reports · 15 topics · 156 accepted review sessions

**Start with OpenAI for the evidence review.** It leads the external individual scores and the scientific reliability measure on the five questions answered by all three providers. It also ranks first against Anthropic across 15 questions. Use Google to widen a literature search and Anthropic to develop worked examples and challenge implementation assumptions.

These are recommendations for this research program. The archive labels establish provider families without confirming the exact model versions or settings that produced the papers.

## Ranking on the five shared questions

Each report’s score is the mean of two individual reviewers from the other provider families. Each topic counts equally. Higher is better on a 10-point scale.

| Author | External individual | External comparative | 60/40 | All six | Reliability¹ |
| --- | ---: | ---: | ---: | ---: | ---: |
| OpenAI | 7.22 | 7.43 | 7.31 | 7.38 | 7.09 |
| Google | 7.05 | 7.21 | 7.12 | 7.52 | 6.48 |
| Anthropic | 7.00 | 7.44 | 7.18 | 7.35 | 6.43 |

¹ Reliability uses the external individual ratings of accuracy, citation integrity and strength of evidence. The 60/40 column gives individual reviews 60% and comparisons 40%. The all-six average includes the author’s own family in both conditions.

**The lead depends on which questions are included.** OpenAI leads on knowledge graphs and mastery, Google on interference, and Anthropic on cross-course reinforcement and knowledge granularity. Dropping mastery puts Anthropic first. OpenAI leads on scientific reliability in all five leave-one-topic-out checks.

**The broader comparison is steadier.** On the 15 questions answered by both OpenAI and Anthropic, OpenAI leads 7.33 to 7.17 and wins 10 of 15. The mean lead stays positive after every single-topic omission. Google has no report for ten of those questions. Its five-topic result cannot be extended to them.

## What changes when providers review their own work?

On the five shared topics, each number is the reviewer’s grade on its provider family’s report minus the average from the two other reviewers. Adjustment subtracts the same reviewer’s average difference on rival reports within the topic.

| Author and reviewer family | Individual gap | After adjustment | Comparative gap | After adjustment |
| --- | ---: | ---: | ---: | ---: |
| OpenAI | +0.11 | +0.76 | +0.21 | +1.43 |
| Google | +0.98 | +0.90 | +1.37 | +1.27 |
| Anthropic | +0.34 | +0.47 | +0.45 | +0.35 |

Google has the largest raw gap in both conditions. Including same-provider grades changes the individual leader from OpenAI to Google. OpenAI’s comparative gap rises after adjustment because Astra grades competing papers substantially lower than the other reviewers do. These findings describe rating patterns. They cannot establish that reviewers recognized authorship or acted intentionally.

There is no single independent judge common to all three providers. On the broader 15-topic comparison, Neon alone grades both competing families externally. It gives Anthropic 7.35 and OpenAI 7.33 individually. That narrow reversal is a reason to give more weight to the reliability evidence than to small overall differences.

## What to take from each provider

* **OpenAI** is the first choice for scientific checking, synthesis and calibration. Its strongest product proposal tests how often students later fail after a mastery certification. Its literature search was narrower, and opaque export markers often prevented tracing original citations.
* **Google** surfaced more research traditions and handled the prompt most completely on the five shared questions. Its sparse-graph example explains why a plausible edge might justify testing a learner while still being too weak to award credit. External reviewers found fewer fully supporting links among those checked.
* **Anthropic** led on clarity and supplied useful worked examples for multi-step problems. Numerical claims and links from laboratory results to product rules still need scrutiny.

For the five-topic external individual sample, OpenAI led on full support among checked links at 75/109. Anthropic and OpenAI were close in the number of sampled claims with at least one fully supporting citation, 74/150 and 73/150 respectively. Evidence of a claim from elsewhere cannot recover a missing original citation.

[Full paper](StudyHarness-final.md) · [Interactive results](../docs/advanced.html) · [Self-preference analysis](Self-preference.md) · [Topic guide](Topic-guide.md) · [Data and reproduction](../README.md#verification)
