# Eval run: rewrite-after

Date 2026-12-20. 98 questions, 84 answerable. Retrieval `rerank`, depth 10. Answers by `google:gemini-3.5-flash-lite` from the top 8.

## Retrieval (answerable questions)

| | all | sk | en | paraphrase | everyday | multi | near-miss | by-number |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hit@1 | 0.95 | 0.95 | 0.95 | 1.00 | 0.92 | 0.67 | 1.00 | 1.00 |
| hit@5 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| MRR@10 | 0.97 | 0.97 | 0.97 | 1.00 | 0.95 | 0.83 | 1.00 | 1.00 |

## Answers

| | all | sk | en | paraphrase | everyday | multi | near-miss | by-number |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| refusal accuracy | 0.99 | 0.98 | 1.00 | 1.00 | 0.96 | 1.00 | 1.00 | 1.00 |
| citation precision | 0.84 | 0.80 | 0.87 | 0.86 | 0.78 | 0.79 | 1.00 | 1.00 |
| citation recall | 0.97 | 0.96 | 0.98 | 0.99 | 0.94 | 0.92 | 1.00 | 1.00 |
| answer language | 0.99 | 1.00 | 0.98 | 0.98 | 1.00 | 1.00 | 1.00 | 1.00 |

## LLM calls

| Call | Calls | Measured | Input tokens | Output tokens | Seconds, median | Seconds, max |
| --- | --- | --- | --- | --- | --- | --- |
| Query | 98 | 98 | 159 | 40 | 0.9 | 7.5 |
| Ranking | 98 | 98 | 15,097 | 17 | 1.6 | 6.0 |
| ModelAnswer | 98 | 98 | 6,779 | 113 | 1.5 | 5.5 |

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
| lc-10 | sk | paraphrase | 1 | yes | 311/2001 paragraf-122b |
| cc-01 | sk | paraphrase | 1 | yes | 311/2001 paragraf-8, 40/1964 paragraf-7 |
| cc-02 | en | paraphrase | 1 | yes | 40/1964 paragraf-8 |
| cc-03 | sk | paraphrase | 1 | yes | 40/1964 paragraf-101 |
| cc-04 | en | paraphrase | 1 | yes | 40/1964 paragraf-134 |
| cc-05 | sk | paraphrase | 1 | yes | 40/1964 paragraf-476, 40/1964 paragraf-476b |
| cc-06 | en | paraphrase | 1 | yes | 40/1964 paragraf-619 |
| cc-07 | sk | paraphrase | 1 | yes | 40/1964 paragraf-623 |
| cc-08 | en | paraphrase | 1 | yes | 40/1964 paragraf-46 |
| cc-09 | sk | paraphrase | 1 | yes | 40/1964 paragraf-657, 40/1964 paragraf-658, 40/1964 paragraf-659 |
| cc-10 | en | paraphrase | 1 | yes | 40/1964 paragraf-39a |
| tl-01 | en | paraphrase | 1 | yes | 455/1991 paragraf-6, 455/1991 paragraf-7, 455/1991 paragraf-8 |
| tl-02 | sk | paraphrase | 1 | yes | 455/1991 paragraf-2 |
| tl-03 | en | paraphrase | 1 | yes | 455/1991 paragraf-10 |
| tl-04 | sk | paraphrase | 1 | yes | 455/1991 paragraf-13 |
| tl-05 | en | paraphrase | 1 | yes | 455/1991 paragraf-49 |
| tl-06 | sk | paraphrase | 1 | yes | 455/1991 paragraf-17 |
| cp-01 | en | paraphrase | 1 | yes | 108/2024 paragraf-20 |
| cp-02 | sk | paraphrase | 1 | yes | 108/2024 paragraf-22, 40/1964 paragraf-624, 40/1964 paragraf-852m |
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
| ca-07 | en | paraphrase | 1 | yes | 185/2015 paragraf-45, 185/2015 paragraf-93 |
| it-01 | sk | paraphrase | 1 | yes | 595/2003 paragraf-9 |
| it-02 | en | paraphrase | 1 | yes | 595/2003 paragraf-15, 595/2003 paragraf-15a |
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
| ev-02 | sk | everyday | 1 | yes | 311/2001 paragraf-38, 311/2001 paragraf-61 |
| ev-03 | en | everyday | 3 | yes | 311/2001 paragraf-63, 311/2001 paragraf-64, 311/2001 paragraf-68, 311/2001 paragraf-72 |
| ev-04 | sk | everyday | 1 | yes | 311/2001 paragraf-69 |
| ev-05 | en | everyday | 1 | yes | 40/1964 paragraf-135 |
| ev-06 | sk | everyday | 1 | yes | 40/1964 paragraf-473 |
| ev-07 | sk | everyday | 1 | yes | 40/1964 paragraf-100, 40/1964 paragraf-101, 40/1964 paragraf-110 |
| ev-08 | en | everyday | 1 | yes | 595/2003 paragraf-9 |
| ev-09 | sk | everyday | 1 | yes | 40/1964 paragraf-710, 40/1964 paragraf-712c |
| ev-10 | en | everyday | 1 | yes | 311/2001 paragraf-75 |
| ev-11 | en | everyday | 1 | yes | 311/2001 paragraf-103 |
| ev-12 | sk | everyday | 1 | yes | 311/2001 paragraf-91 |
| ev-13 | en | everyday | 1 | yes | 311/2001 paragraf-123, 311/2001 paragraf-98 |
| ev-14 | sk | everyday | 1 | yes | 311/2001 paragraf-97 |
| ev-15 | en | everyday | 1 | yes | 311/2001 paragraf-45, 311/2001 paragraf-59, 311/2001 paragraf-67, 311/2001 paragraf-72 |
| ev-16 | en | everyday | 1 | yes | 40/1964 paragraf-127 |
| ev-17 | sk | everyday | 1 | yes | 40/1964 paragraf-8, 40/1964 paragraf-9 |
| ev-18 | en | everyday | 1 | yes | 40/1964 paragraf-619 |
| ev-19 | sk | everyday | 1 | yes | 40/1964 paragraf-139 |
| ev-20 | sk | everyday | 1 | yes | 595/2003 paragraf-12, 595/2003 paragraf-3 |
| ev-21 | en | everyday | 1 | yes | 595/2003 paragraf-3, 595/2003 paragraf-6, 595/2003 paragraf-9 |
| ev-22 | sk | everyday | 3 | no |  |
| ev-23 | en | everyday | 1 | yes | 108/2024 paragraf-7 |
| ev-24 | sk | everyday | 1 | yes | 108/2024 paragraf-13 |
| ev-25 | en | everyday | 1 | yes | 185/2015 paragraf-35, 185/2015 paragraf-37 |
| ev-26 | sk | everyday | 1 | yes | 185/2015 paragraf-41 |
| mp-01 | en | multi | 1 | yes | 311/2001 paragraf-62, 311/2001 paragraf-76 |
| mp-02 | sk | multi | 2 | yes | 40/1964 paragraf-619, 40/1964 paragraf-623 |
| mp-03 | en | multi | 1 | yes | 311/2001 paragraf-121, 311/2001 paragraf-97 |
| mp-04 | sk | multi | 1 | yes | 311/2001 paragraf-122, 311/2001 paragraf-122b |
| mp-05 | en | multi | 2 | yes | 595/2003 paragraf-15, 595/2003 paragraf-35, 595/2003 paragraf-5 |
| mp-06 | sk | multi | 1 | yes | 311/2001 paragraf-166, 311/2001 paragraf-168, 311/2001 paragraf-169, 311/2001 paragraf-64, 311/2001 paragraf-68 |
| nm-01 | en | near-miss | 1 | yes | 311/2001 paragraf-13 |
| nm-02 | en | near-miss | n/a | no |  |
| nm-03 | sk | near-miss | n/a | no |  |
| nm-04 | en | near-miss | n/a | no |  |
| nm-05 | sk | near-miss | n/a | no |  |
| dr-01 | sk | by-number | 1 | yes | 311/2001 paragraf-52 |
| dr-02 | en | by-number | 1 | yes | 40/1964 paragraf-420 |
| dr-03 | sk | by-number | 1 | yes | 455/1991 paragraf-25 |
| dr-04 | en | by-number | 1 | yes | 185/2015 paragraf-7 |
