# Eval run: rewrite-before

Date 2026-12-20. 98 questions, 84 answerable. Retrieval `rerank`, depth 10. Answers by `google:gemini-3.5-flash-lite` from the top 8.

## Retrieval (answerable questions)

| | all | sk | en | paraphrase | everyday | multi | near-miss | by-number |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hit@1 | 0.89 | 0.85 | 0.93 | 0.98 | 0.69 | 1.00 | 1.00 | 1.00 |
| hit@5 | 0.93 | 0.90 | 0.95 | 1.00 | 0.77 | 1.00 | 1.00 | 1.00 |
| MRR@10 | 0.91 | 0.88 | 0.94 | 0.99 | 0.73 | 1.00 | 1.00 | 1.00 |

## Answers

| | all | sk | en | paraphrase | everyday | multi | near-miss | by-number |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| refusal accuracy | 0.94 | 0.92 | 0.96 | 1.00 | 0.77 | 1.00 | 1.00 | 1.00 |
| citation precision | 0.84 | 0.81 | 0.87 | 0.84 | 0.80 | 0.81 | 1.00 | 1.00 |
| citation recall | 0.92 | 0.89 | 0.94 | 0.99 | 0.75 | 1.00 | 1.00 | 1.00 |
| answer language | 0.97 | 1.00 | 0.95 | 0.98 | 0.95 | 1.00 | 1.00 | 1.00 |

## LLM calls

| Call | Calls | Measured | Input tokens | Output tokens | Seconds, median | Seconds, max |
| --- | --- | --- | --- | --- | --- | --- |
| Ranking | 98 | 24 | 15,613 | 17 | 1.5 | 5.5 |
| ModelAnswer | 98 | 23 | 6,595 | 124 | 1.7 | 13.1 |

Responses cached before 2026-12-16 have no recorded tokens or time.

## Per question

| Question | Lang | Kind | Rank | Answered | Cited |
| --- | --- | --- | --- | --- | --- |
| lc-01 | en | paraphrase | 1 | yes | 311/2001 paragraf-45 |
| lc-02 | sk | paraphrase | 1 | yes | 311/2001 paragraf-62, 311/2001 paragraf-63 |
| lc-03 | en | paraphrase | 1 | yes | 311/2001 paragraf-76 |
| lc-04 | sk | paraphrase | 1 | yes | 311/2001 paragraf-103 |
| lc-05 | en | paraphrase | 1 | yes | 311/2001 paragraf-91 |
| lc-06 | sk | paraphrase | 1 | yes | 311/2001 paragraf-97 |
| lc-07 | en | paraphrase | 1 | yes | 311/2001 paragraf-48 |
| lc-08 | sk | paraphrase | 1 | yes | 311/2001 paragraf-129 |
| lc-09 | en | paraphrase | 1 | yes | 311/2001 paragraf-83a |
| lc-10 | sk | paraphrase | 1 | yes | 311/2001 paragraf-122b, 311/2001 paragraf-252m |
| cc-01 | sk | paraphrase | 1 | yes | 311/2001 paragraf-8, 40/1964 paragraf-7 |
| cc-02 | en | paraphrase | 1 | yes | 40/1964 paragraf-8 |
| cc-03 | sk | paraphrase | 1 | yes | 40/1964 paragraf-101 |
| cc-04 | en | paraphrase | 1 | yes | 40/1964 paragraf-134 |
| cc-05 | sk | paraphrase | 2 | yes | 40/1964 paragraf-476, 40/1964 paragraf-476a |
| cc-06 | en | paraphrase | 1 | yes | 40/1964 paragraf-619 |
| cc-07 | sk | paraphrase | 1 | yes | 40/1964 paragraf-623 |
| cc-08 | en | paraphrase | 1 | yes | 40/1964 paragraf-46 |
| cc-09 | sk | paraphrase | 1 | yes | 40/1964 paragraf-657, 40/1964 paragraf-658, 40/1964 paragraf-659 |
| cc-10 | en | paraphrase | 1 | yes | 40/1964 paragraf-39a |
| tl-01 | en | paraphrase | 1 | yes | 455/1991 paragraf-12, 455/1991 paragraf-29, 455/1991 paragraf-6, 455/1991 paragraf-7, 455/1991 paragraf-8 |
| tl-02 | sk | paraphrase | 1 | yes | 455/1991 paragraf-2 |
| tl-03 | en | paraphrase | 1 | yes | 455/1991 paragraf-10 |
| tl-04 | sk | paraphrase | 1 | yes | 455/1991 paragraf-13 |
| tl-05 | en | paraphrase | 1 | yes | 455/1991 paragraf-49 |
| tl-06 | sk | paraphrase | 1 | yes | 455/1991 paragraf-17 |
| cp-01 | en | paraphrase | 1 | yes | 108/2024 paragraf-20 |
| cp-02 | sk | paraphrase | 1 | yes | 108/2024 paragraf-22, 40/1964 paragraf-624 |
| cp-03 | en | paraphrase | 1 | yes | 108/2024 paragraf-7 |
| cp-04 | sk | paraphrase | 1 | yes | 108/2024 paragraf-13 |
| cp-05 | en | paraphrase | 1 | yes | 108/2024 paragraf-31 |
| cp-06 | sk | paraphrase | 1 | yes | 108/2024 paragraf-6 |
| cp-07 | en | paraphrase | 1 | yes | 108/2024 paragraf-12 |
| ca-01 | en | paraphrase | 1 | yes | 185/2015 paragraf-32 |
| ca-02 | sk | paraphrase | 1 | yes | 185/2015 paragraf-35, 185/2015 paragraf-37 |
| ca-03 | en | paraphrase | 1 | yes | 185/2015 paragraf-90 |
| ca-04 | sk | paraphrase | 1 | yes | 185/2015 paragraf-42 |
| ca-05 | en | paraphrase | 1 | yes | 185/2015 paragraf-41 |
| ca-06 | sk | paraphrase | 1 | yes | 185/2015 paragraf-76 |
| ca-07 | en | paraphrase | 1 | yes | 185/2015 paragraf-44, 185/2015 paragraf-45, 185/2015 paragraf-93 |
| it-01 | sk | paraphrase | 1 | yes | 595/2003 paragraf-9 |
| it-02 | en | paraphrase | 1 | yes | 595/2003 paragraf-15, 595/2003 paragraf-15a, 595/2003 paragraf-43 |
| it-03 | sk | paraphrase | 1 | yes | 595/2003 paragraf-33, 595/2003 paragraf-52zzn, 595/2003 paragraf-52zzp, 595/2003 paragraf-52zzpa |
| it-04 | en | paraphrase | 1 | yes | 595/2003 paragraf-49 |
| it-05 | sk | paraphrase | 1 | yes | 595/2003 paragraf-50, 595/2003 paragraf-50aa |
| it-06 | en | paraphrase | 1 | yes | 595/2003 paragraf-30 |
| it-07 | sk | paraphrase | 1 | yes | 595/2003 paragraf-32, 595/2003 paragraf-41, 595/2003 paragraf-49 |
| na-01 | sk | paraphrase | n/a | no |  |
| na-02 | en | paraphrase | n/a | no |  |
| na-03 | sk | paraphrase | n/a | no |  |
| na-04 | en | paraphrase | n/a | no |  |
| na-05 | sk | paraphrase | n/a | no |  |
| na-06 | en | paraphrase | n/a | no |  |
| na-07 | sk | paraphrase | n/a | no |  |
| na-08 | en | paraphrase | n/a | no |  |
| na-09 | sk | paraphrase | n/a | no |  |
| na-10 | en | paraphrase | n/a | no |  |
| ev-01 | en | everyday | 1 | yes | 311/2001 paragraf-122 |
| ev-02 | sk | everyday | 1 | yes | 311/2001 paragraf-61 |
| ev-03 | en | everyday | 2 | yes | 311/2001 paragraf-64, 311/2001 paragraf-68 |
| ev-04 | sk | everyday | 1 | yes | 311/2001 paragraf-69 |
| ev-05 | en | everyday | >10 | no |  |
| ev-06 | sk | everyday | 1 | yes | 40/1964 paragraf-473 |
| ev-07 | sk | everyday | >10 | no |  |
| ev-08 | en | everyday | 1 | yes | 595/2003 paragraf-9 |
| ev-09 | sk | everyday | 2 | yes | 40/1964 paragraf-710, 40/1964 paragraf-712c |
| ev-10 | en | everyday | 1 | yes | 311/2001 paragraf-75 |
| ev-11 | en | everyday | 1 | yes | 311/2001 paragraf-103 |
| ev-12 | sk | everyday | 1 | yes | 311/2001 paragraf-152, 311/2001 paragraf-91 |
| ev-13 | en | everyday | 1 | yes | 311/2001 paragraf-123, 311/2001 paragraf-252m |
| ev-14 | sk | everyday | 1 | yes | 311/2001 paragraf-97 |
| ev-15 | en | everyday | 1 | yes | 311/2001 paragraf-59, 311/2001 paragraf-61, 311/2001 paragraf-67, 311/2001 paragraf-69, 311/2001 paragraf-72 |
| ev-16 | en | everyday | 1 | yes | 40/1964 paragraf-127, 40/1964 paragraf-415, 40/1964 paragraf-5 |
| ev-17 | sk | everyday | >10 | no |  |
| ev-18 | en | everyday | 1 | yes | 40/1964 paragraf-619 |
| ev-19 | sk | everyday | 1 | yes | 40/1964 paragraf-139 |
| ev-20 | sk | everyday | >10 | no |  |
| ev-21 | en | everyday | >10 | no |  |
| ev-22 | sk | everyday | >10 | no |  |
| ev-23 | en | everyday | 1 | yes | 108/2024 paragraf-7 |
| ev-24 | sk | everyday | 1 | yes | 108/2024 paragraf-13 |
| ev-25 | en | everyday | 1 | yes | 185/2015 paragraf-35, 185/2015 paragraf-37 |
| ev-26 | sk | everyday | 1 | yes | 185/2015 paragraf-41 |
| mp-01 | en | multi | 1 | yes | 311/2001 paragraf-62, 311/2001 paragraf-76 |
| mp-02 | sk | multi | 1 | yes | 40/1964 paragraf-619, 40/1964 paragraf-621, 40/1964 paragraf-622, 40/1964 paragraf-623 |
| mp-03 | en | multi | 1 | yes | 311/2001 paragraf-121, 311/2001 paragraf-97 |
| mp-04 | sk | multi | 1 | yes | 311/2001 paragraf-122, 311/2001 paragraf-122b |
| mp-05 | en | multi | 1 | yes | 595/2003 paragraf-11, 595/2003 paragraf-15, 595/2003 paragraf-35 |
| mp-06 | sk | multi | 1 | yes | 311/2001 paragraf-166, 311/2001 paragraf-64, 311/2001 paragraf-68 |
| nm-01 | en | near-miss | 1 | yes | 311/2001 paragraf-13 |
| nm-02 | en | near-miss | n/a | no |  |
| nm-03 | sk | near-miss | n/a | no |  |
| nm-04 | en | near-miss | n/a | no |  |
| nm-05 | sk | near-miss | n/a | no |  |
| dr-01 | sk | by-number | 1 | yes | 311/2001 paragraf-52 |
| dr-02 | en | by-number | 1 | yes | 40/1964 paragraf-420 |
| dr-03 | sk | by-number | 1 | yes | 455/1991 paragraf-25 |
| dr-04 | en | by-number | 1 | yes | 185/2015 paragraf-7 |
