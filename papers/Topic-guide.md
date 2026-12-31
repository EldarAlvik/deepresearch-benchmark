# StudyHarness research priorities by question

**StudyHarness · 31 December 2026**  
Reading and allocation guide · external individual scores out of 10

For the ten original follow-up questions, the external individual ranking gives **eight leads to OpenAI, one to Google and one to Anthropic**. The archive already contains work on these questions. The suggestions describe where to start a revision or follow-up. No research or evaluation jobs were started for this recommendation.

Use OpenAI as the default for evidence checking, Google to broaden discovery where tested, and Anthropic for worked examples and implementation critiques. The proposed second role is a judgment based on these reports. Use a separate reviewer to adjudicate any claim made by the assigned audit provider.

## Suggested leads and checks

The lead column uses the preregistered provider ranking within each question. Alternatives shown in the comparative column are worth reading when the choice changes. Gaps compare the two best unrounded external individual scores.

### Original follow-up topics

| Topic | Lead | Score | Gap | Comparative leader | What to use or verify |
| --- | --- | ---: | ---: | ---: | ---: |
| 02 · Spacing and understanding | OpenAI | 7.44 | 0.44 | Anthropic | Keep an extra state for a connection only when it changes what to practice or when. Have Anthropic separate content effects from the scheduler. |
| 03 · Understanding over time | OpenAI | 7.47 | 0.18 | OpenAI | Measure remaining knowledge separately from decay rate. Use Anthropic’s cue-based probes to test whether apparent forgetting reverses. Both variants per source count. |
| 04 · Reconstruction and first principles | OpenAI | 7.87 | 0.35 | OpenAI | Use recall and reconstruction as complementary skills. Test when assistance helps without turning a single interaction into an abandonment rule. |
| 05 · Transfer and method selection | OpenAI | 7.28 | 0.07 | Anthropic | Lead the evidence review. Anthropic should design the counterexamples and new transfer items. Its comparative and practical scores are stronger. |
| 06 · Knowledge graphs | OpenAI | 7.64 | 0.79 | OpenAI | Use graph structure to select diagnostic questions. Bring in Google’s sparse-edge calculation before propagating credit. |
| 07 · Learning per hour | OpenAI | 7.48 | 0.17 | OpenAI | Measure actual bottlenecks and vary spacing separately from remediation. Check time costs against an equal-time control. |
| 08 · Genuine mastery | OpenAI | 7.79 | 0.96 | OpenAI | Validate mastery against future unaided failures. Google’s treatment of uncertainty can inform the follow-up design. |
| 09 · Interference and misconceptions | Google | 7.20 | 0.03 | Anthropic | Retain the circumstances in which a misconception appeared. Have Anthropic check the contrasts and recurrence denominators. The individual lead is only 0.03. |
| 10 · Complex problem solving | Anthropic | 7.65 | 0.45 | Anthropic | Use its worked examples to separate opportunities from demonstrated skills. Add OpenAI’s first unaided attempt as the delayed endpoint. |
| 11 · Audit of the four pedagogy papers | OpenAI | 7.15 | 0.18 | Anthropic | Use its evidence grades to locate numerical cutoffs that need tests. For an independent audit, assign each claim to someone outside its author family and use human adjudication on disputed trials. |

### Additional archive topics

| Topic | Lead | Score | Gap | Comparative leader | What to use or verify |
| --- | --- | ---: | ---: | ---: | ---: |
| 12 · Sleep and study timing | Anthropic | 7.10 | 0.10 | OpenAI | Separate distributed practice from the incremental effect of sleep. Recheck the direct nap comparison before recommending it. |
| 13 · Cross-course reinforcement | Anthropic | 7.31 | 0.20 | OpenAI | Teach assumptions in both directions. Google’s mathematical examples and OpenAI’s evidence checks can test whether a link really transferred. |
| 14 · Fatigue and session length | OpenAI | 7.59 | 0.39 | Anthropic | Compare time spent learning with total elapsed time. Establish how often a fatigue detector produces false alarms before deployment. |
| 15 · Automaticity | OpenAI | 7.38 | 0.09 | OpenAI | Test whether efficient performance preserves explanation. Ask Anthropic to distinguish within-learner changes from differences between learners. |
| 16 · Knowledge granularity | Anthropic | 7.46 | 0.14 | Anthropic | Try a reversible diagnostic branch before changing a curriculum map. Google contributes a useful distinction between what to diagnose and what to schedule. |

Where a Google report was absent, the ranking covers only OpenAI and Anthropic. These topics supply no evidence that Google would have done better or worse. This is a recommendation from the expanded benchmark, with no attempt to extrapolate performance from the older connection-retention pilot. New courses or model generations could change the allocation.

## All 37 reports

Use the eight-character report code to locate the matching assessment in the blind record. I is the external individual mean. C is the external comparative mean. The blended score gives them weights 60% and 40%. Reliability uses external individual grades. The two editorial notes per paper were written before the author key was opened and sometimes draw on a same-family review. Reviewer identifiers H, O and G mean Opus, Astra and Neon. The review IDs in parentheses identify the evidence for the strength and caution respectively.

### 02 · Spacing and understanding

**OpenAI · 7.44** external individual mean

- **Astra · 4EDE22A3** — I 7.44 · C 7.60 · Blended 7.50 · Reliability 7.12
  - Track a connection separately when doing so changes which question the tutor asks or when it asks it. (H07)
  - The driving-app experiment does not isolate the scheduling effect claimed for it. (O22)

**Anthropic · 7.00** external individual mean

- **Claude · A4097AC0** — I 7.00 · C 7.61 · Blended 7.24 · Reliability 6.40
  - Test practice on connections separately from changes to the scheduler. (G44)
  - The cited benchmark does not establish that FSRS-6 had the best recall calibration. (H22)

### 03 · Understanding over time

Two distinct variants per source were averaged before comparing families. No best-of-two selection was made.

**OpenAI · 7.47** external individual mean

- **Astra-A · 14A76F4F** — I 7.48 · C 7.92 · Blended 7.65 · Reliability 7.23
  - Distinguish extra repetitions today from relearning in a later session. (G43)
  - The report gives later rehearsal a stronger role than the cited long-term follow-up established. (H06)
- **Astra-B · ACE94FB6** — I 7.47 · C 7.75 · Blended 7.58 · Reliability 7.27
  - Separate how much survives from how slowly it decays. A higher starting point can explain a later advantage. (G43)
  - Incidental retrieval is a plausible explanation for retention, but its contribution is uncertain. (H37)

**Anthropic · 7.29** external individual mean

- **Claude-A · A171ACEF** — I 7.25 · C 7.48 · Blended 7.34 · Reliability 6.60
  - Check whether gains with a tutor survive removal of the help. (G43)
  - An immediate unaided exam cannot establish long-lasting harm from AI assistance. (H21)
- **Claude-B · A3CE2501** — I 7.34 · C 7.94 · Blended 7.58 · Reliability 6.73
  - Look at individual questions. Large gains and losses can cancel out in an unchanged course average. (H36)
  - The mechanics follow-up does not show the clean split between retained concepts and lost analytic skills claimed here. (H36)

### 04 · Reconstruction and first principles

**OpenAI · 7.87** external individual mean

- **Astra · 48F6081C** — I 7.87 · C 8.11 · Blended 7.96 · Reliability 7.62
  - A student can learn to derive a result, recall it directly and still need the derivation to recover from a lapse. (H23)
  - A study of when assistance helps does not specify when a tutor should abandon derivation. (O08)

**Anthropic · 7.52** external individual mean

- **Claude · 3C88B9A2** — I 7.52 · C 7.74 · Blended 7.61 · Reliability 6.74
  - Use successful reconstruction after a lapse to decide how much direct recall practice is useful. (G45)
  - Expertise reversal alone cannot establish that an expert gains nothing from re-deriving a familiar equation. (H08)

### 05 · Transfer and method selection

**OpenAI · 7.28** external individual mean

- **Astra · 35DCB66D** — I 7.28 · C 7.42 · Blended 7.34 · Reliability 7.07
  - Teach learners to group problems by the relationships that determine the method. (G46)
  - The medium-sized benefit reported for retrieving principles failed to generalize cleanly to the randomized study. (H09)

**Anthropic · 7.21** external individual mean

- **Claude · B3E2D022** — I 7.21 · C 7.86 · Blended 7.47 · Reliability 6.48
  - Offer plausible competing methods and remove wording that gives the right choice away. (H24)
  - A larger observed benefit at 30 days does not establish that discrimination became more durable. The interaction was inconclusive. (H24)

### 06 · Knowledge graphs

**OpenAI · 7.64** external individual mean

- **ChatGPT · EA7926F1** — I 7.64 · C 7.51 · Blended 7.59 · Reliability 7.45
  - Use the graph to select questions without automatically crediting neighboring skills. (H31)
  - Failure on a composite task can still weakly inform several uncertain components. (O16)

**Anthropic · 6.86** external individual mean

- **Claude · E836C673** — I 6.86 · C 7.47 · Blended 7.10 · Reliability 6.42
  - Ask whether guesses and slips can actually be distinguished before interpreting inferred mastery. (G38)
  - The description of all graph-model gains as small and short-lived goes beyond the comparisons examined. (H16)

**Google · 6.82** external individual mean

- **Neon · 6D2CE654** — I 6.82 · C 7.15 · Blended 6.95 · Reliability 6.32
  - Show how sparse true links can produce many false positives even with good benchmark accuracy. (G38)
  - The report combines error rates for inferences from successes and failures that the source treats separately. (H01)

### 07 · Learning per hour

**OpenAI · 7.48** external individual mean

- **ChatGPT · BC0B3CAD** — I 7.48 · C 8.01 · Blended 7.69 · Reliability 7.72
  - Prioritize a prerequisite when mistakes in current work reveal a real bottleneck. (H25)
  - Changing remediation and future spacing together makes it hard to identify which one caused a gain. (O10)

**Anthropic · 7.31** external individual mean

- **Claude · 7D4A90D0** — I 7.31 · C 7.52 · Blended 7.40 · Reliability 7.01
  - Investigate whether the same integration error blocks progress in several subjects. (O25)
  - One calculus course offers limited grounds for generalizing spaced practice to other problem types. (H10)

### 08 · Genuine mastery

**OpenAI · 7.79** external individual mean

- **ChatGPT · 7370676A** — I 7.79 · C 7.81 · Blended 7.80 · Reliability 7.82
  - Measure how many students who passed the mastery rule later fail independently. (H32)
  - The information gained from a second spaced success depends on what the task rules out. (O17)

**Google · 6.82** external individual mean

- **Neon · 6EC66FE6** — I 6.82 · C 7.00 · Blended 6.89 · Reliability 6.40
  - Let uncertainty about mastery grow after gaps and reflect it in certification decisions. (G39)
  - The cited study does not show that automated judges systematically reward polished but incorrect reasoning. (H17)

**Anthropic · 6.21** external individual mean

- **Claude · 1F2B1F35** — I 6.21 · C 7.19 · Blended 6.60 · Reliability 5.58
  - Consider the limits of successive relearning in college mathematics when setting mastery criteria. (G39)
  - The fixed rule valuing one changed case above three near-copies lacks general support. (H02)

### 09 · Interference and misconceptions

**Google · 7.20** external individual mean

- **Neon · 63C67A26** — I 7.20 · C 7.14 · Blended 7.17 · Reliability 6.58
  - Retire dedicated practice while preserving the conditions under which a misconception previously appeared. (O03)
  - A 56% correction rate at follow-up does not imply that 44% of previously corrected errors were forgotten. (O03)

**Anthropic · 7.17** external individual mean

- **Claude · FFEDBD0E** — I 7.17 · C 7.27 · Blended 7.21 · Reliability 6.57
  - Use records of correct responses followed by errors in different contexts to study recurrence. (G40)
  - One or two failures cannot by themselves diagnose a missing prerequisite. (H33)

**OpenAI · 6.82** external individual mean

- **ChatGPT · 05F51D46** — I 6.82 · C 7.19 · Blended 6.97 · Reliability 6.35
  - Pair contrasting examples of interference with exercises that make the consequences of a wrong rule visible. (G40)
  - The report describes a delayed conceptual test as immediate, changing the interpretation of retention. (H03)

### 10 · Complex problem solving

**Anthropic · 7.65** external individual mean

- **Claude · DC3364B4** — I 7.65 · C 8.09 · Blended 7.82 · Reliability 7.13
  - Record the chance to use a skill, its unaided execution and later improvement as three separate observations. (O11)
  - The report treats transfer across response formats more pessimistically than the cited synthesis warrants. (G26)

**OpenAI · 7.20** external individual mean

- **Astra · 0E9BC70F** — I 7.20 · C 7.31 · Blended 7.24 · Reliability 6.85
  - Preserve the first unaided attempt after a delay as a diagnostic observation. (G48)
  - The recommendation for intensive successive relearning of procedures exceeds the direct mathematics evidence. (H11)

### 11 · Audit of the four pedagogy papers

**OpenAI · 7.15** external individual mean

- **ChatGPT · 2663886E** — I 7.15 · C 7.54 · Blended 7.30 · Reliability 7.04
  - Treat the proposed numerical tutoring thresholds as hypotheses to test in the product. (G12)
  - Similar measured learning with greater coverage does not establish that a specific attempt cap is safe. (O27)

**Anthropic · 6.97** external individual mean

- **Claude · 67B6DE9C** — I 6.97 · C 7.62 · Blended 7.23 · Reliability 6.55
  - Identify shared investigators before treating papers as independent replications. (G49)
  - The categorical claim that no human experiments varied tutor prompts overlooks relevant randomized work. (H27)

### 12 · Sleep and study timing

**Anthropic · 7.10** external individual mean

- **Claude · 42623C57** — I 7.10 · C 7.37 · Blended 7.21 · Reliability 6.69
  - Ask whether sleep adds a benefit beyond the spacing already provided by a gap. (O28)
  - The direct comparison does not establish that a nap matched extra study and subsequently outlasted it. (O28)

**OpenAI · 7.00** external individual mean

- **ChatGPT · 67AB7C3C** — I 7.00 · C 7.40 · Blended 7.16 · Reliability 6.46
  - Identify how clock time and elapsed delay can vary together in natural sleep comparisons. (G50)
  - The cited result does not demonstrate an especially strong benefit for unrelated pairs. (H28)

### 13 · Cross-course reinforcement

**Anthropic · 7.31** external individual mean

- **Claude · E807B6DC** — I 7.31 · C 7.44 · Blended 7.36 · Reliability 6.74
  - Check which assumptions transfer in both directions when teaching an analogy. (G41)
  - The claim that changed notation especially disadvantages weaker learners has limited direct evidence. (H34)

**Google · 7.11** external individual mean

- **Neon · 36FC61AA** — I 7.11 · C 7.33 · Blended 7.20 · Reliability 6.51
  - Separate a mathematical operation shared across courses from the physical assumptions of each use. (G34)
  - A comparison of retrieval and study does not isolate the effect of the particular cue being recommended. (O04)

**OpenAI · 7.11** external individual mean

- **ChatGPT · 14F6D950** — I 7.11 · C 7.68 · Blended 7.34 · Reliability 7.22
  - Check whether students learned the same skill independently in each course before crediting transfer. (G41)
  - The Michigan study offers weaker evidence for the suggested student and instructor selection effects than the report implies. (H04)

### 14 · Fatigue and session length

**OpenAI · 7.59** external individual mean

- **ChatGPT · EDFC67DF** — I 7.59 · C 7.51 · Blended 7.56 · Reliability 7.34
  - Evaluate a break both per minute of instruction and per minute of total elapsed study time. (O14)
  - Performance on a familiar item has yet to be validated as a way to distinguish fatigue from other problems. (O14)

**Anthropic · 7.19** external individual mean

- **Claude · BE4F352A** — I 7.19 · C 7.61 · Blended 7.36 · Reliability 6.88
  - Account for false alarms when trying to detect rare states such as boredom. (G51)
  - The report blurs a pooled benefit with a preregistered replication that found no significant benefit. (H14)

### 15 · Automaticity

**OpenAI · 7.38** external individual mean

- **ChatGPT · AF72F4DA** — I 7.38 · C 8.06 · Blended 7.65 · Reliability 7.38
  - Include reliability, low attention demands and the ability to explain a step in the definition of fluency. (G30)
  - The vector-skill gain within a group is presented as though it were the gain relative to a control. (O15)

**Anthropic · 7.28** external individual mean

- **Claude · 7754C360** — I 7.28 · C 7.18 · Blended 7.24 · Reliability 6.79
  - Distinguish changes in speed within one learner from speed differences between learners. (G52)
  - The cited review leaves the interaction between time pressure, anxiety and strategy choice uncertain. (H15)

### 16 · Knowledge granularity

**Anthropic · 7.46** external individual mean

- **Claude · C346E119** — I 7.46 · C 7.83 · Blended 7.60 · Reliability 6.83
  - Try a reversible diagnostic branch before splitting a curriculum unit permanently. (O05)
  - Different initial accuracies and learning curves alone do not identify distinct skills. (O05)

**Google · 7.32** external individual mean

- **Neon · AF2D8AA8** — I 7.32 · C 7.43 · Blended 7.37 · Reliability 6.60
  - Compare the extra practice a learner needs against any gain in predictive accuracy. (G42)
  - A cross-sectional hydrodynamics result cannot estimate how many of the same learners retained a misconception for years. (H05)

**OpenAI · 6.76** external individual mean

- **ChatGPT · F7FFA08C** — I 6.76 · C 6.96 · Blended 6.84 · Reliability 6.61
  - Use worked-example evidence to question whether testing ever smaller pieces will improve delayed problem solving. (G42)
  - The whole-task and part-task groups had different exposure despite the report describing it as equal. (H35)

[Open the dashboard](../docs/advanced.html) · [All report scores](../docs/data/Report-scores.csv) · [Allocation table](../docs/data/Topic-priorities.csv)
