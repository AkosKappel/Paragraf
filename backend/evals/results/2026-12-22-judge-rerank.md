# Eval run: judge-rerank

Date 2026-12-22. 98 questions, 84 answerable. Retrieval `rerank`, depth 10. Answers by `google:gemini-3.5-flash-lite` from the top 8.

## Retrieval (answerable questions)

| | all | sk | en | paraphrase | everyday | multi | near-miss | by-number |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hit@1 | 0.94 | 0.93 | 0.95 | 0.98 | 0.92 | 0.67 | 1.00 | 1.00 |
| hit@5 | 0.99 | 0.98 | 1.00 | 0.98 | 1.00 | 1.00 | 1.00 | 1.00 |
| MRR@10 | 0.96 | 0.95 | 0.97 | 0.98 | 0.96 | 0.83 | 1.00 | 1.00 |

## Answers

| | all | sk | en | paraphrase | everyday | multi | near-miss | by-number |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| refusal accuracy | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| citation precision | 0.81 | 0.75 | 0.86 | 0.82 | 0.78 | 0.65 | 1.00 | 1.00 |
| citation recall | 0.96 | 0.95 | 0.98 | 0.97 | 0.98 | 0.83 | 1.00 | 1.00 |
| answer language | 0.98 | 1.00 | 0.95 | 0.98 | 1.00 | 0.83 | 1.00 | 1.00 |
| faithfulness | 0.90 | 0.85 | 0.95 | 0.91 | 0.88 | 0.83 | 1.00 | 1.00 |

## LLM calls

| Call | Calls | Measured | Input tokens | Output tokens | Seconds, median | Seconds, max |
| --- | --- | --- | --- | --- | --- | --- |
| Query | 98 | 98 | 159 | 40 | 0.9 | 7.5 |
| Ranking | 98 | 98 | 14,869 | 16 | 2.0 | 16.5 |
| ModelAnswer | 98 | 98 | 6,836 | 114 | 3.3 | 30.7 |
| Verdict | 84 | 84 | 1,650 | 27 | 1.4 | 38.4 |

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
| cc-05 | sk | paraphrase | 1 | yes | 40/1964 paragraf-476, 40/1964 paragraf-476b |
| cc-06 | en | paraphrase | 1 | yes | 40/1964 paragraf-619 |
| cc-07 | sk | paraphrase | 1 | yes | 40/1964 paragraf-623 |
| cc-08 | en | paraphrase | 1 | yes | 40/1964 paragraf-46 |
| cc-09 | sk | paraphrase | 1 | yes | 40/1964 paragraf-657, 40/1964 paragraf-658, 40/1964 paragraf-659, 40/1964 paragraf-660, 40/1964 paragraf-662 |
| cc-10 | en | paraphrase | 1 | yes | 40/1964 paragraf-39a, 40/1964 paragraf-49 |
| tl-01 | en | paraphrase | 1 | yes | 455/1991 paragraf-5, 455/1991 paragraf-6, 455/1991 paragraf-7 |
| tl-02 | sk | paraphrase | 1 | yes | 455/1991 paragraf-2 |
| tl-03 | en | paraphrase | 1 | yes | 455/1991 paragraf-10 |
| tl-04 | sk | paraphrase | 1 | yes | 455/1991 paragraf-13 |
| tl-05 | en | paraphrase | 1 | yes | 455/1991 paragraf-49 |
| tl-06 | sk | paraphrase | >10 | yes | 455/1991 paragraf-30 |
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
| ca-07 | en | paraphrase | 1 | yes | 185/2015 paragraf-45, 185/2015 paragraf-93 |
| it-01 | sk | paraphrase | 1 | yes | 595/2003 paragraf-9 |
| it-02 | en | paraphrase | 1 | yes | 595/2003 paragraf-15, 595/2003 paragraf-15a |
| it-03 | sk | paraphrase | 1 | yes | 595/2003 paragraf-33, 595/2003 paragraf-52zzp |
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
| ev-03 | en | everyday | 3 | yes | 311/2001 paragraf-64, 311/2001 paragraf-68, 311/2001 paragraf-72 |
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
| ev-15 | en | everyday | 1 | yes | 311/2001 paragraf-72 |
| ev-16 | en | everyday | 1 | yes | 40/1964 paragraf-127 |
| ev-17 | sk | everyday | 1 | yes | 40/1964 paragraf-8, 40/1964 paragraf-9 |
| ev-18 | en | everyday | 1 | yes | 40/1964 paragraf-619, 40/1964 paragraf-621 |
| ev-19 | sk | everyday | 1 | yes | 40/1964 paragraf-139 |
| ev-20 | sk | everyday | 1 | yes | 595/2003 paragraf-12, 595/2003 paragraf-3 |
| ev-21 | en | everyday | 1 | yes | 595/2003 paragraf-3, 595/2003 paragraf-6, 595/2003 paragraf-9 |
| ev-22 | sk | everyday | 2 | yes | 455/1991 paragraf-19, 455/1991 paragraf-25 |
| ev-23 | en | everyday | 1 | yes | 108/2024 paragraf-7 |
| ev-24 | sk | everyday | 1 | yes | 108/2024 paragraf-13 |
| ev-25 | en | everyday | 1 | yes | 185/2015 paragraf-35, 185/2015 paragraf-37 |
| ev-26 | sk | everyday | 1 | yes | 185/2015 paragraf-41 |
| mp-01 | en | multi | 1 | yes | 311/2001 paragraf-62, 311/2001 paragraf-63, 311/2001 paragraf-76 |
| mp-02 | sk | multi | 2 | yes | 40/1964 paragraf-599, 40/1964 paragraf-621, 40/1964 paragraf-623 |
| mp-03 | en | multi | 1 | yes | 311/2001 paragraf-121, 311/2001 paragraf-97 |
| mp-04 | sk | multi | 1 | yes | 311/2001 paragraf-122, 311/2001 paragraf-122b |
| mp-05 | en | multi | 2 | yes | 595/2003 paragraf-15, 595/2003 paragraf-5 |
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

## Claims rejected by the judge (`google:gemini-3.1-flash-lite`)

- tl-01: The sources [1, 2, 3] do not collectively support the claim that "a person" (generally) must meet these conditions; the sources specify that these requirements apply differently depending on whether the entity is a natural person, a legal entity, or a foreign person (e.g., source [1] distinguishes between the requirements for a natural person and the requirements for the statutory body of a legal entity, and source [2] mentions the role of a "zodpovedný zástupca" for legal entities).
- tl-04: Osoby uvedené v odpovedi ("dedičia zo zákona, ak niet dedičov zo závetu, alebo dedičia zo závetu") nepredstavujú úplný zoznam osôb, ktoré môžu podľa zdroja pokračovať v živnosti (zdroj obsahuje aj pozostalého manžela a správcu dedičstva).
- tl-04: Podmienka získania vlastného živnostenského oprávnenia do šiestich mesiacov sa podľa zdroja vzťahuje na situáciu, kedy osoba nemôže ďalej prevádzkovať živnosť, ak toto oprávnenie nezíska; zdroj však v odseku 6 uvádza výnimku pre pozostalého manžela, ktorý môže pokračovať v živnosti aj po tejto lehote na základe pôvodného oprávnenia.
- cp-04: "a to bez predchádzajúceho výslovného súhlasu spotrebiteľa" - podľa zdroja [1] sa výslovný súhlas spotrebiteľa vzťahuje len na osobnú návštevu v domácnosti alebo na pracovisku, nie na telefonické alebo iné kontaktovanie v čase mimo víkendov a noci. Zákaz kontaktovania počas víkendov a noci je v texte zdroja [1] formulovaný ako absolútny.
- it-03: "prípadne v období od 1. januára 2023 do 31. decembra 2024 vo výške 140 eur mesačne, ak dieťa nedovŕšilo 18 rokov veku" - Source [2] includes a crucial exception ("to neplatí, ak sa na vyživované dieťa poskytuje dotácia na podporu výchovy k stravovacím návykom dieťaťa"), which the answer omits, making the statement incomplete and potentially misleading regarding the conditions of the 140-euro bonus.
- ev-16: The claim that "owners must not excessively bother neighbors with things like falling leaves... beyond a measure appropriate to the circumstances" is not supported by source [1]. Section 127(1) lists several specific annoyances (noise, dust, smoke, etc.) and mentions "shadowing" (tienením), but it does not list "falling leaves" as one of the prohibited annoyances.
- ev-20: Príjem získaný darovaním nie je predmetom dane [1] - Source [1] explicitly states in § 3 par. 2 letter a) that income obtained by gifting is not subject to tax, BUT it contains an exception: "okrem darov poskytnutých v súvislosti s výkonom činnosti podľa § 5 alebo § 6 a darov, ktoré boli poskytnuté poskytovateľovi zdravotnej starostlivosti od držiteľa" (except for gifts provided in connection with the performance of activities under § 5 or § 6 and gifts provided to a healthcare provider from a holder). The answer claims a blanket exemption for all gifts, which is not supported by the cited text.
- ev-20: Príjem získaný darovaním nie je predmetom dane [8] - Source [8] states in § 12 par. 7 letter b) that income obtained by gifting is not subject to tax, BUT it contains an exception: "okrem darov, ktoré boli poskytnuté poskytovateľovi zdravotnej starostlivosti od držiteľa" (except for gifts provided to a healthcare provider from a holder). The answer claims a blanket exemption for all gifts, which is not supported by the cited text.
- ev-22: Oprava bicyklov sa považuje za voľnú živnosť, ak pre ňu nie je ustanovená odborná spôsobilosť [1]. (Sources [1] and [2] define what a "free trade" (voľná živnosť) is, but they do not mention or classify "bicycle repair".)
- mp-02: The sources do not explicitly state that the 24-month period is the general deadline for all cases, as source [1] mentions "do uplynutia doby podľa § 619 ods. 1 až 4", which points to different regulation than the one quoted in [3] (which refers to § 599). While the answer cites both [1] and [3] for the 24-month period, the sources provided do not strictly align in defining the duration and terms in the way implied.
