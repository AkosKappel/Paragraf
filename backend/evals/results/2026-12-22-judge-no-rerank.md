# Eval run: judge-no-rerank

Date 2026-12-22. 98 questions, 84 answerable. Retrieval `rewrite`, depth 10. Answers by `google:gemini-3.5-flash-lite` from the top 20.

## Retrieval (answerable questions)

| | all | sk | en | paraphrase | everyday | multi | near-miss | by-number |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hit@1 | 0.67 | 0.59 | 0.74 | 0.77 | 0.58 | 0.67 | 0.00 | 0.25 |
| hit@5 | 0.93 | 0.93 | 0.93 | 0.96 | 0.92 | 1.00 | 0.00 | 0.75 |
| MRR@10 | 0.77 | 0.72 | 0.82 | 0.85 | 0.67 | 0.81 | 0.11 | 0.54 |

## Answers

| | all | sk | en | paraphrase | everyday | multi | near-miss | by-number |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| refusal accuracy | 0.98 | 0.96 | 1.00 | 0.98 | 0.96 | 1.00 | 1.00 | 1.00 |
| citation precision | 0.84 | 0.78 | 0.90 | 0.84 | 0.83 | 0.78 | 1.00 | 1.00 |
| citation recall | 0.96 | 0.93 | 0.99 | 0.97 | 0.94 | 0.92 | 1.00 | 1.00 |
| answer language | 0.98 | 1.00 | 0.95 | 1.00 | 0.96 | 0.83 | 1.00 | 1.00 |
| faithfulness | 0.91 | 0.85 | 0.98 | 0.93 | 0.88 | 0.83 | 1.00 | 1.00 |

## LLM calls

| Call | Calls | Measured | Input tokens | Output tokens | Seconds, median | Seconds, max |
| --- | --- | --- | --- | --- | --- | --- |
| Query | 98 | 98 | 159 | 40 | 0.9 | 7.5 |
| ModelAnswer | 98 | 98 | 14,969 | 116 | 2.1 | 27.7 |
| Verdict | 82 | 82 | 1,696 | 27 | 1.8 | 10.5 |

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
| cc-05 | sk | paraphrase | 3 | yes | 40/1964 paragraf-476 |
| cc-06 | en | paraphrase | 2 | yes | 40/1964 paragraf-619 |
| cc-07 | sk | paraphrase | 7 | yes | 40/1964 paragraf-622, 40/1964 paragraf-623 |
| cc-08 | en | paraphrase | 1 | yes | 40/1964 paragraf-46 |
| cc-09 | sk | paraphrase | 1 | yes | 40/1964 paragraf-657, 40/1964 paragraf-658, 40/1964 paragraf-659, 40/1964 paragraf-660, 40/1964 paragraf-662 |
| cc-10 | en | paraphrase | 1 | yes | 40/1964 paragraf-39a, 40/1964 paragraf-49 |
| tl-01 | en | paraphrase | 2 | yes | 455/1991 paragraf-6, 455/1991 paragraf-7, 455/1991 paragraf-8 |
| tl-02 | sk | paraphrase | 2 | yes | 455/1991 paragraf-2 |
| tl-03 | en | paraphrase | 1 | yes | 455/1991 paragraf-10 |
| tl-04 | sk | paraphrase | 1 | yes | 455/1991 paragraf-13 |
| tl-05 | en | paraphrase | 1 | yes | 455/1991 paragraf-49 |
| tl-06 | sk | paraphrase | >10 | no |  |
| cp-01 | en | paraphrase | 1 | yes | 108/2024 paragraf-20 |
| cp-02 | sk | paraphrase | 2 | yes | 108/2024 paragraf-22, 40/1964 paragraf-624, 40/1964 paragraf-852l, 40/1964 paragraf-852m |
| cp-03 | en | paraphrase | 1 | yes | 108/2024 paragraf-7 |
| cp-04 | sk | paraphrase | 1 | yes | 108/2024 paragraf-13 |
| cp-05 | en | paraphrase | 3 | yes | 108/2024 paragraf-31 |
| cp-06 | sk | paraphrase | 1 | yes | 108/2024 paragraf-6 |
| cp-07 | en | paraphrase | 1 | yes | 108/2024 paragraf-12 |
| ca-01 | en | paraphrase | 1 | yes | 185/2015 paragraf-32 |
| ca-02 | sk | paraphrase | 1 | yes | 185/2015 paragraf-35, 185/2015 paragraf-37 |
| ca-03 | en | paraphrase | 1 | yes | 185/2015 paragraf-90 |
| ca-04 | sk | paraphrase | 1 | yes | 185/2015 paragraf-42 |
| ca-05 | en | paraphrase | 1 | yes | 185/2015 paragraf-41 |
| ca-06 | sk | paraphrase | 3 | yes | 185/2015 paragraf-76 |
| ca-07 | en | paraphrase | 1 | yes | 185/2015 paragraf-45, 185/2015 paragraf-93 |
| it-01 | sk | paraphrase | 1 | yes | 595/2003 paragraf-9 |
| it-02 | en | paraphrase | 3 | yes | 595/2003 paragraf-15, 595/2003 paragraf-15a, 595/2003 paragraf-52zzzc |
| it-03 | sk | paraphrase | 2 | yes | 595/2003 paragraf-33, 595/2003 paragraf-52zzj, 595/2003 paragraf-52zzn, 595/2003 paragraf-52zzp |
| it-04 | en | paraphrase | 1 | yes | 595/2003 paragraf-49 |
| it-05 | sk | paraphrase | 1 | yes | 595/2003 paragraf-50, 595/2003 paragraf-50aa |
| it-06 | en | paraphrase | 1 | yes | 595/2003 paragraf-30 |
| it-07 | sk | paraphrase | 1 | yes | 595/2003 paragraf-32, 595/2003 paragraf-49 |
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
| ev-02 | sk | everyday | 3 | yes | 311/2001 paragraf-38, 311/2001 paragraf-61, 311/2001 paragraf-70 |
| ev-03 | en | everyday | 4 | yes | 311/2001 paragraf-64, 311/2001 paragraf-68, 311/2001 paragraf-72 |
| ev-04 | sk | everyday | 5 | yes | 311/2001 paragraf-69, 311/2001 paragraf-70 |
| ev-05 | en | everyday | 1 | yes | 40/1964 paragraf-135 |
| ev-06 | sk | everyday | 1 | yes | 40/1964 paragraf-473 |
| ev-07 | sk | everyday | 5 | yes | 40/1964 paragraf-100, 40/1964 paragraf-101, 40/1964 paragraf-110 |
| ev-08 | en | everyday | 1 | yes | 595/2003 paragraf-9 |
| ev-09 | sk | everyday | 1 | yes | 40/1964 paragraf-710, 40/1964 paragraf-712c |
| ev-10 | en | everyday | 1 | yes | 311/2001 paragraf-75 |
| ev-11 | en | everyday | 1 | yes | 311/2001 paragraf-103 |
| ev-12 | sk | everyday | 1 | yes | 311/2001 paragraf-91 |
| ev-13 | en | everyday | 1 | yes | 311/2001 paragraf-123 |
| ev-14 | sk | everyday | 1 | yes | 311/2001 paragraf-97 |
| ev-15 | en | everyday | 1 | yes | 311/2001 paragraf-59, 311/2001 paragraf-72 |
| ev-16 | en | everyday | 1 | yes | 40/1964 paragraf-127 |
| ev-17 | sk | everyday | 1 | yes | 40/1964 paragraf-8, 40/1964 paragraf-9 |
| ev-18 | en | everyday | 4 | yes | 40/1964 paragraf-619 |
| ev-19 | sk | everyday | 1 | yes | 40/1964 paragraf-139 |
| ev-20 | sk | everyday | 5 | yes | 595/2003 paragraf-3 |
| ev-21 | en | everyday | 5 | yes | 595/2003 paragraf-3, 595/2003 paragraf-6, 595/2003 paragraf-9 |
| ev-22 | sk | everyday | >10 | no |  |
| ev-23 | en | everyday | 6 | yes | 108/2024 paragraf-7 |
| ev-24 | sk | everyday | 2 | yes | 108/2024 paragraf-13 |
| ev-25 | en | everyday | 1 | yes | 185/2015 paragraf-37 |
| ev-26 | sk | everyday | 5 | yes | 185/2015 paragraf-41 |
| mp-01 | en | multi | 1 | yes | 311/2001 paragraf-62, 311/2001 paragraf-76 |
| mp-02 | sk | multi | 2 | yes | 40/1964 paragraf-599, 40/1964 paragraf-623 |
| mp-03 | en | multi | 1 | yes | 311/2001 paragraf-121, 311/2001 paragraf-97 |
| mp-04 | sk | multi | 1 | yes | 311/2001 paragraf-122, 311/2001 paragraf-122b |
| mp-05 | en | multi | 3 | yes | 595/2003 paragraf-11, 595/2003 paragraf-15, 595/2003 paragraf-5 |
| mp-06 | sk | multi | 1 | yes | 311/2001 paragraf-166, 311/2001 paragraf-169, 311/2001 paragraf-64, 311/2001 paragraf-68 |
| nm-01 | en | near-miss | 9 | yes | 311/2001 paragraf-13 |
| nm-02 | en | near-miss | n/a | no |  |
| nm-03 | sk | near-miss | n/a | no |  |
| nm-04 | en | near-miss | n/a | no |  |
| nm-05 | sk | near-miss | n/a | no |  |
| dr-01 | sk | by-number | 2 | yes | 311/2001 paragraf-52 |
| dr-02 | en | by-number | 1 | yes | 40/1964 paragraf-420 |
| dr-03 | sk | by-number | 2 | yes | 455/1991 paragraf-25 |
| dr-04 | en | by-number | 6 | yes | 185/2015 paragraf-7 |

## Claims rejected by the judge (`google:gemini-3.1-flash-lite`)

- cc-09: V texte odpovede sa uvádza, že pri výpožičke ide o "vec (jednotlivo určenú)", avšak zdroj [2] túto charakteristiku neobsahuje.
- it-01: "pri predaji nehnuteľnosti nadobudnutej dedením v priamom rade započítava aj doba od nadobudnutia poručiteľom" - While § 9 ods. 1 písm. b) mentions the period for the decedent (poručiteľ), it is § 9 ods. 1 písm. o) that explicitly establishes the rule about the time calculation (započítanie doby) including the decedent's ownership period, which the answer omits citing.
- it-03: "Na 16-ročné dieťa si môžete uplatniť daňový bonus vo výške 50 eur mesačne, ak dieťa dovŕšilo 15 rokov veku a nedovŕšilo 18 rokov veku (uplatňuje sa poslednýkrát za kalendárny mesiac, v ktorom dieťa dovŕši 18 rokov veku) [2]." - Source [2] states this bonus is for children who have reached 15 years and NOT yet 18 years, and that it is for the last time in the month the child turns 18. However, the answer says this applies to a 16-year-old in a way that implies it is the current standard, whereas Source [4] § 52zzp (4) stipulates that from January 1, 2023, to December 31, 2024, the bonus is 140 euros for children under 18. The answer cites [2] which refers to the permanent wording of the law (effective from Jan 1, 2025 according to [4]), creating confusion about which rule applies currently.
- it-03: "Pre obdobie od 1. januára 2023 do 31. decembra 2024 je suma tohto daňového bonusu 50 eur mesačne [4]." - Source [4] § 52zzp (4) states the amount for a child who has not reached 18 years is 140 euros per month. The 50 euro amount in [4] § 52zzp (4) (a) applies to children who have reached 18 years. The answer incorrectly assigns the 50 euro rate to the 16-year-old for this period.
- ev-07: Ak uplynulo už päť rokov, právo sa pravdepodobne premlčalo, pokiaľ nebola premlčacia doba prerušená, uznaná dlhom alebo nejde o právo priznané rozhodnutím súdu - Zdroje neobsahujú informácie o "prerušení" premlčacej doby.
- ev-08: The source [1] § 9 par. 1 c) states that income from the sale of a movable thing is exempt except if it was included in business assets and it is sold within five years from its removal from business assets; it does not state that such income is *always* exempt after five years from removal from business assets, nor does it provide a general exemption for movable property (like a car) if it was *not* business property.
- ev-08: The source [1] does not contain a general rule that selling a personal car is exempt from tax after five years; it only addresses the taxation/exemption of movable items in the context of business assets.
- ev-20: The source § 3 (2) (a) mentions "príjem získaný vydaním, darovaním alebo dedením nehnuteľnosti... alebo hnuteľnej veci". However, it does not explicitly state that money (cash/financial gift) is considered a "hnuteľná vec" (movable asset) for the purposes of this exemption, nor does the text clarify that a gift of money is tax-exempt. The source exempts the "gift" of property/assets, but does not explicitly categorize a monetary gift as such an exempt item.
- mp-06: Zamestnávateľ nesmie ... s ňou okamžite skončiť pracovný pomer [1, 5] (The sources state that the employer cannot give a *notice of termination* (výpoveď) during the protected period, but the statement implies this restriction applies to *instant termination* (okamžité skončenie) as well, which is partially contradicted by source [5] § 68(3) as it allows termination by notice for some of these groups, and more broadly, the claim conflates "výpoveď" with "okamžité skončenie".)
