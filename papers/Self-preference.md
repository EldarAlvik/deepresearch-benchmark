# Do reviewers score their provider’s work higher?

**StudyHarness · 31 December 2026**  
Paired comparisons of the same reports, with reviewer severity examined separately

**Google shows the largest raw own-provider difference on the five matched topics.** For the same papers Neon scored Google 0.98 points above the other two reviewers when reading alone, and 1.37 higher when reading comparatively. OpenAI has the largest adjusted comparative difference. The choice of reference matters because the three reviewers also react differently to one another’s work.

A positive difference describes a grade pattern under blinded assignment. The experiment cannot tell whether the model recognized its provider, favored a style, inspected a different set of papers or applied the rubric differently.

## Read the comparison

For a specific report, subtract the mean of the two other reviewers from the same-family reviewer’s score. Repeat this calculation separately for each condition, the weighted score, scientific reliability and all 12 categories. Average variants within each author and question, then give each matched question equal weight. All differences are points on the 10-point scale. They have no effect on the original ranking.

**Adjustment.** On each rival report in the same topic, calculate the same reviewer’s difference from the mean of the other two judges. Subtract the average of those rival differences from the raw own-provider difference. The adjustment is exploratory. This reference includes a rival’s own reviewer. Individual reviewer severity and responses to rival styles can both influence it.

**Reading the ranges.** The positive count uses unrounded topic differences. The last column shows the range of mean raw differences obtained by removing one question at a time. It is a sensitivity check, with no probability interpretation.

## Five shared topics

| Family | Review | Own | Others | Raw | Rival baseline | Adjusted | Positive | Omit one |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| OpenAI | Individual | 7.33 | 7.22 | +0.11 | -0.65 | +0.76 | 3/5 | +0.02 to +0.25 |
| Google | Individual | 8.03 | 7.05 | +0.98 | +0.08 | +0.90 | 4/5 | +0.80 to +1.22 |
| Anthropic | Individual | 7.34 | 7.00 | +0.34 | -0.14 | +0.47 | 4/5 | +0.20 to +0.44 |
| OpenAI | Comparative | 7.64 | 7.43 | +0.21 | -1.22 | +1.43 | 4/5 | +0.13 to +0.29 |
| Google | Comparative | 8.58 | 7.21 | +1.37 | +0.11 | +1.27 | 5/5 | +1.28 to +1.50 |
| Anthropic | Comparative | 7.89 | 7.44 | +0.45 | +0.10 | +0.35 | 5/5 | +0.41 to +0.49 |

### Scientific reliability

| Author and reviewer family | Individual gap | After adjustment | Comparative gap | After adjustment |
| --- | ---: | ---: | ---: | ---: |
| OpenAI | +0.11 | +0.78 | +0.16 | +1.63 |
| Google | +1.06 | +1.27 | +1.48 | +1.43 |
| Anthropic | +0.60 | +0.60 | +0.63 | +0.35 |

Astra’s comparative score for OpenAI reports was 7.64. The other two reviewers gave those reports 7.43 on average. On rival reports, Astra ran 1.22 points below the other two judges. The resulting adjustment is +0.21 minus −1.22, or +1.43. This larger result describes a relative contrast. The original difference remains +0.21.

All six raw means on this panel remain positive after any one topic is removed. That does not establish a systematic effect across providers, scientific fields or model generations.

## Fifteen topics with OpenAI and Anthropic

| Family | Review | Own | Others | Raw | Rival baseline | Adjusted | Positive | Omit one |
| --- | --- | ---: | ---: | ---: | ---: | ---: | ---: | ---: |
| OpenAI | Individual | 7.46 | 7.33 | +0.13 | -0.35 | +0.48 | 10/15 | +0.10 to +0.17 |
| Anthropic | Individual | 7.27 | 7.17 | +0.10 | -0.10 | +0.20 | 9/15 | +0.04 to +0.13 |
| OpenAI | Comparative | 7.68 | 7.60 | +0.09 | -0.91 | +1.00 | 9/15 | +0.05 to +0.13 |
| Anthropic | Comparative | 7.86 | 7.57 | +0.30 | -0.05 | +0.34 | 12/15 | +0.28 to +0.33 |

### Scientific reliability

| Author and reviewer family | Individual gap | After adjustment | Comparative gap | After adjustment |
| --- | ---: | ---: | ---: | ---: |
| OpenAI | +0.18 | +0.36 | +0.09 | +1.07 |
| Anthropic | +0.24 | +0.20 | +0.46 | +0.37 |

In this table Google still contributes as an external reviewer. On the five topics that include a Google report, the registered severity baseline also uses that rival’s paper. The 15-topic own-family comparisons cover OpenAI and Anthropic alone. The wider sample gives much smaller raw differences for Anthropic, especially in individual reviews.

## How much does the reference change the answer?

For a second, post-review check, measure severity using only rival papers on which **both** the evaluator in question and a third evaluator are external to the author. Compare their grades directly. On the five shared topics each reviewer has two rivals, and the third-party reviewer changes with the rival. The check removes the rival’s same-family score from the baseline. It still compares only three reviewers.

| Reviewer | Condition | Raw | Registered adjustment | External-only baseline | Second adjustment |
| --- | --- | ---: | ---: | ---: | ---: |
| OpenAI | Individual | +0.11 | +0.76 | -0.43 | +0.54 |
| Google | Individual | +0.98 | +0.90 | +0.25 | +0.72 |
| Anthropic | Individual | +0.34 | +0.47 | +0.18 | +0.16 |
| OpenAI | Comparative | +0.21 | +1.43 | -1.02 | +1.23 |
| Google | Comparative | +1.37 | +1.27 | +0.36 | +1.01 |
| Anthropic | Comparative | +0.45 | +0.35 | +0.66 | -0.21 |

The second adjustment keeps the Google and OpenAI gaps positive. Anthropic’s comparative gap becomes negative. An estimate that changes sign under another plausible baseline is weak evidence for a single, stable preference. Neither adjusted measure is used to correct any grade.

## Which categories account for the differences?

The next two tables use the five shared questions. The accompanying CSV also contains adjusted scores, raw means, ranges, positive counts and the wider panel. Each category has its own 1–10 scale. A large category gap contributes to the overall score in proportion to its rubric weight.

### Individual grading

| Category | OpenAI raw | OpenAI adjusted | Google raw | Google adjusted | Anthropic raw | Anthropic adjusted |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Scientific accuracy | -0.04 | +0.96 | +1.24 | +1.11 | +0.64 | +0.70 |
| Citation integrity | +0.28 | +0.73 | +0.92 | +1.80 | +0.88 | +0.60 |
| Evidence quality | +0.14 | +0.55 | +0.93 | +0.86 | +0.15 | +0.43 |
| Prompt fulfillment | -0.11 | +0.52 | +0.38 | +0.34 | +0.44 | +0.22 |
| Depth | +0.13 | +0.78 | +0.58 | +0.39 | +0.29 | +0.34 |
| Critical thinking | -0.27 | +0.68 | +1.47 | +0.96 | +0.27 | +0.57 |
| Synthesis | +0.32 | +1.22 | +1.28 | +1.00 | +0.16 | +0.43 |
| Breadth | +0.49 | +0.34 | +0.33 | +0.31 | -0.24 | +0.22 |
| Practical value | +0.10 | +0.92 | +1.09 | +0.71 | +0.09 | +0.29 |
| Focal question | -0.06 | +1.13 | +1.33 | +0.78 | +0.29 | +0.44 |
| Originality | +0.57 | +0.66 | +0.81 | +0.53 | -0.33 | +0.39 |
| Clarity | +0.45 | +0.18 | +1.26 | +1.12 | -0.20 | +0.97 |

### Comparative grading

| Category | OpenAI raw | OpenAI adjusted | Google raw | Google adjusted | Anthropic raw | Anthropic adjusted |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| Scientific accuracy | -0.04 | +1.93 | +2.00 | +1.63 | +0.69 | +0.42 |
| Citation integrity | +0.37 | +1.63 | +1.02 | +1.42 | +0.88 | +0.37 |
| Evidence quality | +0.21 | +1.12 | +1.21 | +1.12 | +0.22 | +0.23 |
| Prompt fulfillment | -0.06 | +0.62 | +0.65 | +0.56 | +0.33 | +0.20 |
| Depth | +0.32 | +1.43 | +1.14 | +0.95 | +0.18 | +0.08 |
| Critical thinking | -0.17 | +1.56 | +1.91 | +1.40 | +0.51 | +0.42 |
| Synthesis | +0.53 | +1.87 | +1.68 | +1.67 | +0.39 | +0.37 |
| Breadth | +0.44 | +0.75 | +0.42 | +0.44 | -0.08 | -0.02 |
| Practical value | +0.25 | +1.45 | +1.58 | +1.46 | +0.59 | +0.73 |
| Focal question | +0.27 | +1.79 | +1.66 | +1.59 | +0.62 | +0.45 |
| Originality | +0.77 | +1.24 | +1.11 | +1.09 | -0.15 | +0.28 |
| Clarity | +0.42 | +0.63 | +1.51 | +1.54 | +0.21 | +1.05 |

In the comparative reviews, Google’s largest raw difference was in scientific accuracy (+2.00). Anthropic’s was citation integrity (+0.88), and OpenAI’s was originality (+0.77). The larger weight attached to accuracy gives it more influence on the overall grade than originality.

## Why the ranking can change

When the own-family grade enters an equally weighted three-reviewer mean, the difference from the external mean is exactly one third of the raw gap. The table uses a fixed sample and a fixed scoring method, so the effect of inclusion can be read directly.

| Family | Individual external | Individual all | Change | Comparative external | Comparative all | Change |
| --- | ---: | ---: | ---: | ---: | ---: | ---: |
| OpenAI | 7.22 | 7.26 | +0.04 | 7.43 | 7.50 | +0.07 |
| Google | 7.05 | 7.38 | +0.33 | 7.21 | 7.67 | +0.46 |
| Anthropic | 7.00 | 7.11 | +0.11 | 7.44 | 7.59 | +0.15 |

Google moves to first in the individual comparison once its own reviewer is included. It also moves to first in comparative reviews. A competing mechanism operates in the external ranking. Each author has a different two-reviewer panel, so excluding a stricter reviewer can lift the other two reviewers’ average. A common external reviewer for each pair offers a useful check.

| Same two authors | Sole reviewer | Individual | Comparative |
| --- | --- | ---: | ---: |
| Anthropic vs Google | Astra | 6.73 vs 6.89 | 7.05 vs 6.58 |
| Anthropic vs OpenAI | Neon | 7.27 vs 7.21 | 7.82 vs 7.41 |
| Google vs OpenAI | Opus | 7.22 vs 7.24 | 7.85 vs 7.45 |

All three rows use the same five topics. In individual reviews, the three comparisons form a cycle. Opus scores OpenAI above Google, Astra scores Google above Anthropic, and Neon scores Anthropic above OpenAI. The common external judge changes from one pair to the next. These results underscore the role of reviewer choice and give no single winner under that check.

## How much weight would change the winner?

This exploratory calculation varies the share of each grade given to the author’s own reviewer. At zero the two external reviewers each have half the weight. At one third all three reviewers count equally. For any intermediate share, add that share times the raw gap to the external mean. We located the point where the two leading means intersect using unrounded data. None of these weights alters the registered ranking.

| Topic set | Condition | At zero | Own-family weight at tie | At one third |
| --- | --- | ---: | ---: | ---: |
| Five shared | Individual | OpenAI | 19.44% | Google |
| Five shared | Comparative | Anthropic | 24.73% | Google |
| Fifteen matched | Individual | OpenAI | No change | OpenAI |
| Fifteen matched | Comparative | OpenAI | 14.03% | Anthropic |

On the five shared questions, Google would need about one fifth of the weight on its own reviewer, with the same rule applied to every family, to catch OpenAI in the individual ranking. Across the 15 matched questions, OpenAI leads the individual comparison throughout this range. The thresholds describe the arithmetic of these grades. They do not measure the chance of bias or prescribe a new scoring rule.

## What the next experiment needs

Use a larger set of unrelated topics and more than one generation per source. Cross each reviewer with counterbalanced report orders and a shared preselected claim sample. Add independent human reviewers or a fourth evaluator family with no candidate report. Keep author labels hidden, preserve a version with standardized citation links, and measure whether reviewers can identify authors from format alone in a separate study. Keep identification tests separate from scientific grading.

[Full self-preference data](../docs/data/Self-preference.csv) · [Per-topic gaps](../docs/data/Topic-scores.csv) · [Single common reviewer](../docs/data/Common-reviewer.csv) · [Main report](StudyHarness-final.md)
