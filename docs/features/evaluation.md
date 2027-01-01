# Evaluation

`uv run paragraf eval --label baseline` runs every question in `backend/evals/questions.jsonl` through retrieval and writes `backend/evals/results/<date>-<label>.md`. `uv run --env-file .env paragraf eval --answers --label baseline` also runs the answer step and adds the answer metrics.

## Question set

98 hand-written questions: 48 in Slovak, 50 in English, 84 answerable and 14 that the corpus cannot answer. Every expected provision was chosen by reading the law text, not from what search returns. Each question has a `kind`:

| Kind | Questions | What it tests |
| --- | --- | --- |
| `paraphrase` | 57 (10 unanswerable) | The first set (2026-12-03): written from the text of the expected §, spread over all six laws |
| `everyday` | 26 | How people ask, in words the law does not use ("my boss wants me to work on Christmas Day") |
| `multi` | 6 | Answers that need two provisions (notice period and severance pay) |
| `near-miss` | 5 (4 unanswerable) | Sounds like another law: maternity benefit, child allowance, patents, alimony are not in the corpus; camera monitoring at work sounds like data protection but is in the Labour Code |
| `by-number` | 4 | A provision named by its number ("Čo upravuje § 52 Zákonníka práce?") |

The last four kinds were added on 2026-12-11, when the reranker brought the first set near its ceiling. Each line names the expected provisions as `(law, anchor)` pairs:

```json
{"id": "ev-01", "lang": "en", "kind": "everyday", "question": "...", "expected": [{"law": "311/2001", "anchor": "paragraf-122"}], "answerable": true}
```

`kind` defaults to `paraphrase`. Reports add a column per kind that has answerable questions. Ids of the first set are prefixed by law (`lc` Labour Code, `cc` Civil Code, `tl` Trade Licensing Act, `cp` Consumer Protection Act, `ca` Copyright Act, `it` Income Tax Act) and `na` for unanswerable; the later ones by kind (`ev`, `mp`, `nm`, `dr`). The unanswerable ones are about laws outside the corpus (traffic, VAT, criminal, family, data protection, building, trademarks). `na-06` asks for the minimum wage amount: the Labour Code mentions the minimum wage many times but never states the amount, so it tests the near miss.

## Metrics

| Metric | Over | Definition |
| --- | --- | --- |
| hit@1, hit@5 | Answerable questions | An expected provision is the first result, or in the top 5 |
| MRR@10 | Answerable questions | Mean of 1 / rank of the first expected provision, 0 if not in the top 10 |
| Refusal accuracy | All questions | Answered when answerable, declined when not |
| Citation precision | Answerable questions that got an answer | Share of cited provisions that are expected |
| Citation recall | Answerable questions | Share of expected provisions that are cited; a refusal counts as 0 |
| Answer language | Questions that got an answer | The answer is in the question's language, by `language.detect` |
| Faithfulness (`--judge`) | Questions that got an answer | Share of answers in which the judge finds no claim that the cited provisions do not back |

Each metric is reported for all questions and for Slovak and English separately. The per-question table gives the rank, whether it answered and what it cited, so failures can be read directly.

The answer step gets the same top 20 as `paragraf ask` (`-k` changes it). Model responses are cached in `backend/evals/cache/<model>/` by a hash of the model and the prompt, and committed, so a rerun with unchanged retrieval and prompt costs no quota and gives the same numbers.

Each response cached since 2026-12-16 keeps the input and output tokens and the seconds of the call that made it, and the report's "LLM calls" table gives them per call type (`Ranking`, `ModelAnswer`): mean tokens, median and slowest time. Older cached responses count as calls without measurements. To measure the current setup, run against an empty cache folder, for example `--cache /tmp/measure`: every call is fresh, the committed cache stays as it is, and a run that fails part way resumes. A full run with answers takes 164 calls, a third of the free tier's 500 requests per model per day.

## Results

Each run's full report is in `backend/evals/results/`.

### The first set (57 questions)

Retrieval on the 47 answerable questions:

| Run | Strategy | hit@1 | hit@5 | MRR@10 | hit@5 sk / en |
| --- | --- | --- | --- | --- | --- |
| [2026-12-03 baseline](../../backend/evals/results/2026-12-03-baseline.md) | Vector, one chunk per § | 0.74 | 0.94 | 0.83 | 0.87 / 1.00 |
| [2026-12-11 hybrid](../../backend/evals/results/2026-12-11-hybrid.md) | Vector + keyword (`ts_rank`), RRF | 0.57 | 0.94 | 0.72 | 0.91 / 0.96 |
| [2026-12-11 rerank](../../backend/evals/results/2026-12-11-rerank.md) | Vector top 20, reranked by the LLM | **0.98** | **1.00** | **0.99** | 1.00 / 1.00 |

Answers on all 57 questions, from the top 8 provisions:

| Run | Retrieval | Model | Refusal accuracy | Citation precision | Citation recall |
| --- | --- | --- | --- | --- | --- |
| [2026-12-11 baseline](../../backend/evals/results/2026-12-11-baseline.md) | Vector | `gemini-3.5-flash-lite` | 0.95 | 0.84 | 0.93 |
| [2026-12-11 rerank](../../backend/evals/results/2026-12-11-rerank.md) | Rerank | `gemini-3.5-flash-lite` | **1.00** | 0.85 | **0.99** |

- **Hybrid search did worse**, mostly on English questions, where keyword search matches nothing ([search](search.md#why-it-is-not-the-default)).
- **The baseline's Slovak misses:** `tl-06` (a sentence deep inside the long § 17 of the Trade Licensing Act) and `ca-04` (the short § 42 of the Copyright Act) missed the top 10, and both were refused, the honest answer. `ca-05` was a model miss: the right § ranked 3rd. The reranker fixed all three; the one question it does not rank first is `cc-05`, at 2nd ([0009](../decisions/0009-llm-reranker-by-default.md)).
- **All 10 unanswerable questions were refused** in both runs: no invented answers.
- **Precision is lowered by extra citations**, mostly a neighbouring § (§ 63 next to § 62 on notice periods) or a transitional provision. Some are fair citations the question set does not list (see the limits below).
- **The set reached its ceiling** with the reranker: its questions paraphrase the text of their §, which suits an LLM judging relevance. That is why the harder kinds were added.

### All 82 questions, by kind

Retrieval (68 answerable):

| Run | Strategy | all | paraphrase | everyday | multi | near-miss | by-number |
| --- | --- | --- | --- | --- | --- | --- | --- |
| [2026-12-11 vector-hard](../../backend/evals/results/2026-12-11-vector-hard.md) | Vector, hit@1 / hit@5 | 0.66 / 0.88 | 0.74 / 0.94 | **0.20 / 0.50** | 0.83 / 1.00 | 0.00 / 1.00 | 0.75 / 1.00 |
| [2026-12-11 rerank-hard](../../backend/evals/results/2026-12-11-rerank-hard.md) | Rerank, hit@1 / hit@5 | 0.94 / 0.97 | 0.98 / 1.00 | **0.70 / 0.80** | 1.00 / 1.00 | 1.00 / 1.00 | 1.00 / 1.00 |

Answers with rerank: refusal accuracy 0.98, citation precision 0.85, recall 0.96; on everyday questions 0.80, 0.80 and 0.80.

### Fallback model (2026-12-15)

[fallback-3.1-flash-lite](../../backend/evals/results/2026-12-15-fallback-3.1-flash-lite.md) runs everything with `gemini-3.1-flash-lite`, the candidate fallback. Ranking matches the default (hit@1 0.94, hit@5 0.97), but refusal accuracy drops to 0.94 and citation precision to 0.79: it answered all four near-miss questions about laws outside the corpus. So it backs up reranking only ([0012](../decisions/0012-fallback-model-for-reranking-only.md)).

### Answer language (2026-12-15)

The first measurement of answer language showed that English questions were almost always answered in Slovak. Each run covers all 82 questions with rerank retrieval and `gemini-3.5-flash-lite`:

| Run | Prompt | Answer language (all / sk / en) | Refusal accuracy | Citation precision | Citation recall |
| --- | --- | --- | --- | --- | --- |
| [language-before](../../backend/evals/results/2026-12-15-language-before.md) | "Answer in the language of the question" in the instructions | 0.53 / 1.00 / **0.09** | 0.98 | 0.85 | 0.96 |
| Rule repeated after the question | "... in the language of the question, even if the sources are in Slovak" | 0.61 / 1.00 / 0.24 | 0.99 | 0.85 | 0.96 |
| Model names the language first | A `language` field before `answer` in the structured output | 0.48 / 1.00 / 0.00 | 0.98 | 0.84 | 0.96 |
| [language-after](../../backend/evals/results/2026-12-15-language-after.md) | Code detects the language and the prompt ends "Write the answer in English." | **0.98 / 1.00 / 0.97** | 0.98 | 0.86 | 0.96 |

The middle two runs were not kept as reports; their numbers are from the run output. In the third, the model labelled most English questions `sk`, following the pages of Slovak sources rather than the question. Naming the language from code fixed it without moving the other metrics ([0011](../decisions/0011-answer-language-named-in-the-prompt.md)).

- **Everyday wording is the weak spot.** Vector search ranks the right § first for 2 of 10 everyday questions. The reranker lifts that to 7, but cannot help when the § is not among the 20 candidates: `ev-05` (a found wallet, Civil Code § 135, 22nd) and `ev-07` (an unpaid loan from five years ago: limitation periods, § 100 and § 101, not in the top 50). The question says "friend" and "lent", the law says "premlčanie"; nothing in the embedding bridges that. Both were refused rather than answered wrongly.
- **Multi-provision questions** are found, but the answer sometimes cites only one of the two: `mp-05` (tax-free allowance and tax rate) cited § 11 and § 35, not § 15.
- **Near misses work:** all four questions about laws outside the corpus were refused, and the camera question found Labour Code § 13.
- **By-number questions** work even with vector search alone, because the § label is part of the embedded text, and the reranker ranks all four first.
- **Next:** more candidates (50 would reach `ev-05`) or rewriting the question into legal terms before searching (needed for `ev-07`). Both were measured on 2026-12-20, below.

### Question rewrite (2026-12-20)

16 more everyday questions came first (26 in all, 98 questions), so the fixes could be told apart. Vector recall@20 on everyday questions: 20 of 26 with the question alone, 22 with 50 candidates, 25 with an LLM rewrite of the question into legal Slovak alone (but one paraphrase and one by-number question lost), and 26 with the rewrite's and the question's results interleaved, which lost nothing elsewhere ([0014](../decisions/0014-rewrite-the-question-before-searching.md)).

| Run | Rewrite | hit@1 all / everyday | hit@5 all / everyday | Refusal accuracy all / everyday | Citation precision | Citation recall all / everyday |
| --- | --- | --- | --- | --- | --- | --- |
| [rewrite-before](../../backend/evals/results/2026-12-20-rewrite-before.md) | No | 0.89 / 0.69 | 0.93 / 0.77 | 0.94 / 0.77 | 0.84 | 0.92 / 0.75 |
| [rewrite-after](../../backend/evals/results/2026-12-20-rewrite-after.md) | Yes | **0.95 / 0.92** | **1.00 / 1.00** | **0.99 / 0.96** | 0.84 | **0.97 / 0.94** |

- **Nine everyday questions improved, none got worse.** `ev-05` (the wallet) and `ev-07` (the old loan) are now answered from Civil Code § 135 and § 100/101.
- **Multi-provision hit@1 fell from 1.00 to 0.67:** `mp-02` and `mp-05` rank their second expected § first. Both are still cited, and `mp-05` now cites § 15, which it missed before.
- **`ev-22`** (repairing bicycles as a trade) finds Trade Licensing Act § 25 third but is refused: the lists of trades are annexes the corpus does not hold.
- The rewrite costs one small call: 159 input and 40 output tokens, 0.9 s at the median.

### Cost per question (2026-12-16)

All 164 calls made fresh, into an empty cache folder ([report](../../backend/evals/results/2026-12-16-live-cost.md)):

| Call | Input tokens | Output tokens | Seconds, median | Seconds, max |
| --- | --- | --- | --- | --- |
| Rerank | 16,092 | 16 | 1.5 | 21.0 |
| Answer | 7,053 | 113 | 1.7 | 12.8 |

- **A question costs about 23,000 input tokens and two requests.** Reranking takes twice the tokens of answering: it reads 20 full § to pick 8. The free tier counts requests, not tokens, so two requests per question is what limits the demo (500 a day).
- **The model calls take about 3 seconds per question at the median,** plus embedding and the database. The slowest calls took 13 to 21 seconds.
- **The free tier was the bottleneck, not the pipeline.** The run took about an hour, because Flash-Lite answered 503 "high demand" for long stretches. The measured seconds cover successful calls only, not those waits.
- **The quality numbers repeat.** Retrieval matched the cached run exactly, and refusal accuracy, citation recall and answer language matched overall; citation precision moved from 0.86 to 0.87. On single kinds, answers moved by up to 0.11 (multi-provision precision 0.89 to 0.78): differences that small between two runs are noise.

### Without reranking, and faithfulness (2026-12-22)

`--judge` adds a second model (`gemini-3.1-flash-lite`, `judge.py`) that lists every claim of an answer its cited provisions do not back. To test the judge, one number was changed in 20 answers it had accepted: it rejected all 20.

| Run | Answers from | Refusal accuracy | Citation precision / recall | Faithfulness | Calls per question |
| --- | --- | --- | --- | --- | --- |
| [judge-rerank](../../backend/evals/results/2026-12-22-judge-rerank.md) | Reranked top 8 | 1.00 | 0.81 / 0.96 | 0.90 | 3 |
| [judge-no-rerank](../../backend/evals/results/2026-12-22-judge-no-rerank.md) | Top 20, not reranked | 0.98 | 0.84 / 0.96 | 0.91 | 2 |

- **Answers are as good without the rerank call,** so `ask` dropped it ([0015](../decisions/0015-answer-from-the-top-20-without-reranking.md)).
- **A real mistake the other metrics miss:** in the run without reranking, `it-03` gives 50 euros as the child tax bonus for a 16-year-old in 2023 and 2024, where § 52zzp says 140. It cites the right §.
- **Both runs leave out exceptions** (gifts, inherited trades), which the judge rejects.
- Some candidate lists came back in a slightly different order than on 2026-12-20 with the same corpus, so part of the rankings and answers are fresh calls. That is why the reranked numbers differ a little from `rewrite-after`.

### New versions of four laws (2027-01-01)

Four laws moved to the versions in force from 2027-01-01 (31 of 594 § changed or new). The expected § of the questions did not change. Same strategy and models as `judge-no-rerank`:

| Run | hit@1 / hit@5 | Refusal accuracy | Citation precision / recall | Faithfulness |
| --- | --- | --- | --- | --- |
| [judge-no-rerank](../../backend/evals/results/2026-12-22-judge-no-rerank.md) | 0.67 / 0.93 | 0.98 | 0.84 / 0.96 | 0.91 |
| [laws-2027-01-01](../../backend/evals/results/2027-01-01-laws-2027-01-01.md) | 0.67 / 0.93 | 0.99 | 0.81 / 0.95 | 0.93 |

- **Retrieval did not move.** Precision fell because five answers cite one or two more §, such as a neighbouring one.
- **`mp-05`** (tax-free allowance and tax rate) no longer cites § 11, but the law is not the cause, see below.
- **`tl-06`** is answered instead of refused, but from § 45 and § 49, not the expected § 17, so the higher refusal accuracy is not a real gain.

### Legal terms in the answer prompt, rejected (2027-01-01)

`mp-05` asks how much of an employee's income is tax-free. The answer should give the allowance of § 11, and did until the question rewrite of 2026-12-20. The rewrite also brings in § 5, a long list of exempt benefits, and the model answers from that list, although § 11 is third among the sources.

The attempt: add the rewritten question to the answer prompt ("In legal terms: ..."), at no extra call.

| Run | Refusal accuracy | Citation precision / recall | Faithfulness |
| --- | --- | --- | --- |
| [laws-2027-01-01](../../backend/evals/results/2027-01-01-laws-2027-01-01.md) | 0.99 | 0.81 / 0.95 | 0.93 |
| [legal-terms](../../backend/evals/results/2027-01-01-legal-terms.md) | 1.00 | 0.81 / 0.96 | **0.85** |

- **Not kept.** Answers with a rejected claim rose from 6 to 13, and `mp-05` still lists exemptions. In single tries before the run it had named the allowance in two of three, so one or two good answers prove little here.
- **The model is the likely limit:** `gemini-3.8-flash` gave the full allowance from the same 20 sources in the one call that finished (two timed out). Its free tier allows 20 requests a day ([0008](../decisions/0008-flash-lite-as-default-model.md)).

## Limits

- Runs locally only: retrieval needs the ingested database, which takes about 90 minutes to build ([0006](../decisions/0006-evals-run-locally.md)). CI checks only that the question set is well formed.
- Expected provisions are whole §. A question answered by one odsek still counts the whole § as the hit.
- One expected provision per question in most cases. Where a second § also answers a question (for example the 14-day withdrawal period in both § 19 and § 20 of the Consumer Protection Act), both are listed, but others may still be missing, which lowers precision unfairly.
- The faithfulness judge is a small model. It catches wrong numbers, but it is strict about left-out exceptions and sometimes about wording, so read the rejected claims in the report, not only the score.
- Since code adds a marker to answers without one (2027-01-01, [answers](answers.md)), the judge's prompt for those few answers changed: the next `--judge` run makes fresh calls for them.
- Latency is measured per call in the eval, not per request in production; tracing covers production.
