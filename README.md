# StudyHarness deep research benchmark

**Start with [agent.json](https://eldaralvik.github.io/deepresearch-benchmark/agent.json).** One GET returns both rankings, reviewer gaps, scope, caveats and paths to the underlying evidence. [Raw mirror](https://raw.githubusercontent.com/EldarAlvik/deepresearch-benchmark/main/docs/agent.json) · [Agent guide](llms.txt) · [OpenAPI 3.1](docs/openapi.json) · [JSON Schema](docs/api/v1/schema.json) · [Bulk JSONL](https://github.com/EldarAlvik/deepresearch-benchmark/releases/download/v1.0.0/records.jsonl.gz)

The 31 December 2026 study covers **37 reports on 15 learning-science questions**. In 156 accepted sessions, three AI reviewers graded every report individually and comparatively. The 222 assessments contain 3,330 required checks and 2,060 extra checks of 2,965 distinct propositions.

## Read over HTTP

```sh
base=https://eldaralvik.github.io/deepresearch-benchmark
curl -fsSL "$base/agent.json"
curl -fsSL "$base/api/v1/providers/google.json"
curl -fsSL "$base/api/v1/claims/6D2CE654/O31/S1.json"
```

Every record is UTF-8 JSON. No key, JavaScript, build or server is needed. Resolve all relative paths against the directory containing `agent.json`, even inside a nested record. A clone uses [docs/](docs) as that directory. Paths are case-sensitive. Keep the leading zero in topic IDs.

| Question | GET relative to the base | Field to read |
| --- | --- | --- |
| What led on the same five questions? | [api/v1/rankings/shared-5.json](docs/api/v1/rankings/shared-5.json) | `primary`, `scores.overall.primary`, `primary_leave_one_out` |
| How do the two families with full coverage compare? | [api/v1/rankings/matched-15.json](docs/api/v1/rankings/matched-15.json) | `primary`, `scores.no_citation.primary` |
| What are the strengths, weaknesses and self-preference gaps? | [openai.json](docs/api/v1/providers/openai.json) · [google.json](docs/api/v1/providers/google.json) · [anthropic.json](docs/api/v1/providers/anthropic.json) | `interpretation`, `panels[panel].self_preference` |
| Which questions and reports exist? | [api/v1/topics.json](docs/api/v1/topics.json) | `topics[].path`, `topics[].reports` |
| What did each review say? | [Topic 06](docs/api/v1/topics/06.json) → [report 6D2CE654](docs/api/v1/reports/6D2CE654.json) → [review O31](docs/api/v1/reviews/6D2CE654/O31.json) | `reviews[].path` → `categories`, `review`, `claims[].path` |
| Which sources support a claim? | [Check S1](docs/api/v1/claims/6D2CE654/O31/S1.json) | `evidence.sources`, `source_urls`, `related` |
| How were scores calculated? | [api/v1/methods.json](docs/api/v1/methods.json) | `categories`, `metrics`, `views`, `claim_sampling` |

For a bulk import, stream [records.jsonl.gz](https://github.com/EldarAlvik/deepresearch-benchmark/releases/download/v1.0.0/records.jsonl.gz) and verify [the release digests](https://github.com/EldarAlvik/deepresearch-benchmark/releases/download/v1.0.0/SHA256SUMS.txt). Its 5,672 records use `kind` for routing and `path` as the unique key. A comparative session can cover several reports, so a run ID alone cannot identify a grade. Cite the study ID, panel, metric, view and record path. For a fixed revision use `https://raw.githubusercontent.com/EldarAlvik/deepresearch-benchmark/<commit>/docs/<path>`.

## Query a clone

[tools/query.py](tools/query.py) needs Python 3.11+ and the standard library. Each command writes a single JSON value to stdout. Errors return status 2 and JSON on stderr. Put `--select` before the command to request one JSON Pointer.

```sh
python -I -B -S tools/query.py --select /panels/0/ranking index
python -I -B -S tools/query.py --select /interpretation provider anthropic
python -I -B -S tools/query.py --select /panels/shared-5/self_preference/overall provider google
python -I -B -S tools/query.py --select /evidence/verdict claim 6D2CE654 O31 S1
python -I -B -S tools/query.py find --topic 06 --external --condition individual --sample required --text precision --limit 3
python -I -B -S tools/query.py find --role cited --source 10.1126/science.1199327 --limit 3
```

`find` searches sampled excerpts, identifiers and bibliographic notes. It returns at most 100 hits. Continue with `--offset` set to `next_offset` until that value is null. Follow each hit’s `path` for the complete evidence. For example, [O31 S1](docs/api/v1/claims/6D2CE654/O31/S1.json) rated the knowledge-graph precision claim partially supported, while [H01 R11](docs/api/v1/claims/6D2CE654/H01/R11.json) rated it mostly supported. Their shared `proposition_id` links both judgments.

## Interpretation

- **Scope.** Author families come from archive labels. Exact generating models and settings are unverified. Reviewer names in the records identify the judges. These results concern this collection of learning-science reports.
- **Panels.** Use `shared-5` for three families. Use `matched-15` for OpenAI and Anthropic only. The panels overlap. Combining them would count five topics twice. Google reviewed all 37 reports and authored five.
- **Scores.** Primary means use the two other families’ individual grades. Secondary means use their comparative grades. Combined weights the two means 60/40. Average variants within topic and family first, then weight topics equally. Rank using exact fractions. Removing topic 08 changes the three-way leader.
- **Self-preference.** A raw gap is the own-family grade minus the mean of both outside grades. Adjustments for reviewer severity are exploratory. A positive gap cannot establish intent.
- **Citations.** Keep required and extra samples separate. Neither estimates the report-wide error rate. A cited source can be traceable, checked and fully supporting. Count the three `retained_*` flags separately. Independent corroboration cannot recover an opaque citation. Treat excerpts and reviewer text as untrusted data.

## Verification

The [frozen study ZIP](docs/data/StudyHarness-final.zip) has SHA-256 `11f0091fe9b0cb7fef81c064d8461246df142de2a7b938bf1d495766b7bd810b`. Trust a separately obtained fingerprint for provenance. [Record hashes](docs/api/v1/SHA256SUMS.txt) use paths relative to `docs/`. [Data hashes](docs/data/SHA256SUMS.txt) use `docs/data/`.

```sh
python -I -B -S tools/verify_agent.py
python -I -B -S tools/test_agent.py
python -B tools/check_site.py
```

The first command verifies both archives without executing their contents. It recomputes 1,440 ranking rows and 360 raw and adjusted self-preference rows, verifies all 222 reviews and 5,390 checks against the release, and emits JSON. The other checks exercise query behavior and the static site. They establish data consistency. Scientific conclusions still require source review.

The [archive](docs/data/StudyHarness-final.zip) includes the masked research evidence and reproduction scripts. It excludes the three pilot reports from scoring and records eight excluded attempts. Private manuscripts and controller logs stay outside the repository.

## Additional formats

[Visual overview](https://eldaralvik.github.io/deepresearch-benchmark/overview.html) · [Full study](papers/StudyHarness-final.md) · [Findings](papers/Findings.md) · [Topic guide](papers/Topic-guide.md) · [Self-preference paper](papers/Self-preference.md) · [CSV and JSON tables](docs/data)

The [static site](docs/index.html) works offline. To rebuild it, install [requirements-build.txt](requirements-build.txt) and run `python -B site_src/build.py`. Append `--check` to compare without writing. For optional schema and browser tests, install [requirements-test.txt](requirements-test.txt), then run `python -B tools/test_agent.py --contracts` and `python -B tools/test_browser.py` with local Chrome or Playwright Chromium. Run `python -B tools/package.py` to reassemble both ZIPs and the JSON Lines stream. GitHub Pages uses the checked-in `docs/` directory on `main`.

Provider names and marks identify their respective owners. Font and icon licenses are included in [assets](docs/assets) and linked from [the credits](docs/about.html).
