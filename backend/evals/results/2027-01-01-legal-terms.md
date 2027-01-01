# Eval run: legal-terms

Date 2027-01-01. 98 questions, 84 answerable. Retrieval `rewrite`, depth 10. Answers by `google:gemini-3.5-flash-lite` from the top 20.

## Retrieval (answerable questions)

| | all | sk | en | paraphrase | everyday | multi | near-miss | by-number |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| hit@1 | 0.67 | 0.59 | 0.74 | 0.77 | 0.58 | 0.67 | 0.00 | 0.25 |
| hit@5 | 0.93 | 0.93 | 0.93 | 0.96 | 0.92 | 1.00 | 0.00 | 0.75 |
| MRR@10 | 0.77 | 0.72 | 0.82 | 0.85 | 0.68 | 0.81 | 0.11 | 0.54 |

## Answers

| | all | sk | en | paraphrase | everyday | multi | near-miss | by-number |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| refusal accuracy | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 | 1.00 |
| citation precision | 0.81 | 0.77 | 0.85 | 0.81 | 0.80 | 0.68 | 1.00 | 1.00 |
| citation recall | 0.96 | 0.95 | 0.98 | 0.97 | 0.98 | 0.83 | 1.00 | 1.00 |
| answer language | 0.99 | 1.00 | 0.98 | 1.00 | 1.00 | 0.83 | 1.00 | 1.00 |
| faithfulness | 0.85 | 0.76 | 0.93 | 0.87 | 0.81 | 0.67 | 1.00 | 1.00 |

## LLM calls

| Call | Calls | Measured | Input tokens | Output tokens | Seconds, median | Seconds, max |
| --- | --- | --- | --- | --- | --- | --- |
| Query | 98 | 98 | 159 | 40 | 0.9 | 7.5 |
| ModelAnswer | 98 | 98 | 15,353 | 134 | 1.7 | 4.6 |
| Verdict | 84 | 84 | 1,761 | 33 | 0.7 | 2.6 |

## Per question

| Question | Lang | Kind | Rank | Answered | Cited |
| --- | --- | --- | --- | --- | --- |
| lc-01 | en | paraphrase | 1 | yes | 311/2001 paragraf-45 |
| lc-02 | sk | paraphrase | 1 | yes | 311/2001 paragraf-62, 311/2001 paragraf-63 |
| lc-03 | en | paraphrase | 1 | yes | 311/2001 paragraf-76 |
| lc-04 | sk | paraphrase | 1 | yes | 311/2001 paragraf-103 |
| lc-05 | en | paraphrase | 1 | yes | 311/2001 paragraf-91 |
| lc-06 | sk | paraphrase | 1 | yes | 311/2001 paragraf-97 |
| lc-07 | en | paraphrase | 1 | yes | 311/2001 paragraf-252o, 311/2001 paragraf-48 |
| lc-08 | sk | paraphrase | 1 | yes | 311/2001 paragraf-129 |
| lc-09 | en | paraphrase | 1 | yes | 311/2001 paragraf-83a |
| lc-10 | sk | paraphrase | 1 | yes | 311/2001 paragraf-122b |
| cc-01 | sk | paraphrase | 1 | yes | 40/1964 paragraf-7 |
| cc-02 | en | paraphrase | 1 | yes | 40/1964 paragraf-8 |
| cc-03 | sk | paraphrase | 1 | yes | 40/1964 paragraf-101 |
| cc-04 | en | paraphrase | 1 | yes | 40/1964 paragraf-130, 40/1964 paragraf-134 |
| cc-05 | sk | paraphrase | 3 | yes | 40/1964 paragraf-476, 40/1964 paragraf-476a, 40/1964 paragraf-476b |
| cc-06 | en | paraphrase | 2 | yes | 40/1964 paragraf-619 |
| cc-07 | sk | paraphrase | 7 | yes | 40/1964 paragraf-623 |
| cc-08 | en | paraphrase | 1 | yes | 40/1964 paragraf-46 |
| cc-09 | sk | paraphrase | 1 | yes | 40/1964 paragraf-657, 40/1964 paragraf-659 |
| cc-10 | en | paraphrase | 1 | yes | 40/1964 paragraf-39a, 40/1964 paragraf-49 |
| tl-01 | en | paraphrase | 2 | yes | 455/1991 paragraf-6, 455/1991 paragraf-7 |
| tl-02 | sk | paraphrase | 2 | yes | 455/1991 paragraf-2 |
| tl-03 | en | paraphrase | 1 | yes | 455/1991 paragraf-10 |
| tl-04 | sk | paraphrase | 1 | yes | 455/1991 paragraf-13 |
| tl-05 | en | paraphrase | 1 | yes | 455/1991 paragraf-49 |
| tl-06 | sk | paraphrase | >10 | yes | 455/1991 paragraf-30, 455/1991 paragraf-45, 455/1991 paragraf-49 |
| cp-01 | en | paraphrase | 1 | yes | 108/2024 paragraf-20 |
| cp-02 | sk | paraphrase | 2 | yes | 108/2024 paragraf-22, 40/1964 paragraf-852m |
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
| it-02 | en | paraphrase | 3 | yes | 595/2003 paragraf-15, 595/2003 paragraf-52zzzc |
| it-03 | sk | paraphrase | 2 | yes | 595/2003 paragraf-33, 595/2003 paragraf-52zzn, 595/2003 paragraf-52zzp |
| it-04 | en | paraphrase | 1 | yes | 595/2003 paragraf-41, 595/2003 paragraf-49, 595/2003 paragraf-52t |
| it-05 | sk | paraphrase | 1 | yes | 595/2003 paragraf-50, 595/2003 paragraf-50aa |
| it-06 | en | paraphrase | 1 | yes | 595/2003 paragraf-30 |
| it-07 | sk | paraphrase | 1 | yes | 595/2003 paragraf-32, 595/2003 paragraf-38, 595/2003 paragraf-41, 595/2003 paragraf-49 |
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
| ev-02 | sk | everyday | 3 | yes | 311/2001 paragraf-38, 311/2001 paragraf-61 |
| ev-03 | en | everyday | 4 | yes | 311/2001 paragraf-64, 311/2001 paragraf-68, 311/2001 paragraf-72 |
| ev-04 | sk | everyday | 5 | yes | 311/2001 paragraf-69 |
| ev-05 | en | everyday | 1 | yes | 40/1964 paragraf-135 |
| ev-06 | sk | everyday | 1 | yes | 40/1964 paragraf-461, 40/1964 paragraf-473 |
| ev-07 | sk | everyday | 5 | yes | 40/1964 paragraf-100, 40/1964 paragraf-101 |
| ev-08 | en | everyday | 1 | yes | 595/2003 paragraf-9 |
| ev-09 | sk | everyday | 1 | yes | 40/1964 paragraf-710, 40/1964 paragraf-712c |
| ev-10 | en | everyday | 1 | yes | 311/2001 paragraf-75 |
| ev-11 | en | everyday | 1 | yes | 311/2001 paragraf-103 |
| ev-12 | sk | everyday | 1 | yes | 311/2001 paragraf-91 |
| ev-13 | en | everyday | 1 | yes | 311/2001 paragraf-123 |
| ev-14 | sk | everyday | 1 | yes | 311/2001 paragraf-97 |
| ev-15 | en | everyday | 1 | yes | 311/2001 paragraf-72 |
| ev-16 | en | everyday | 1 | yes | 40/1964 paragraf-127, 40/1964 paragraf-5 |
| ev-17 | sk | everyday | 1 | yes | 40/1964 paragraf-8, 40/1964 paragraf-9 |
| ev-18 | en | everyday | 4 | yes | 40/1964 paragraf-619 |
| ev-19 | sk | everyday | 1 | yes | 40/1964 paragraf-139 |
| ev-20 | sk | everyday | 4 | yes | 595/2003 paragraf-3 |
| ev-21 | en | everyday | 5 | yes | 595/2003 paragraf-3, 595/2003 paragraf-6 |
| ev-22 | sk | everyday | >10 | yes | 455/1991 paragraf-19, 455/1991 paragraf-25 |
| ev-23 | en | everyday | 6 | yes | 108/2024 paragraf-10, 108/2024 paragraf-7 |
| ev-24 | sk | everyday | 2 | yes | 108/2024 paragraf-13 |
| ev-25 | en | everyday | 1 | yes | 185/2015 paragraf-37 |
| ev-26 | sk | everyday | 5 | yes | 185/2015 paragraf-19, 185/2015 paragraf-41 |
| mp-01 | en | multi | 1 | yes | 311/2001 paragraf-62, 311/2001 paragraf-76 |
| mp-02 | sk | multi | 2 | yes | 40/1964 paragraf-599, 40/1964 paragraf-621, 40/1964 paragraf-623 |
| mp-03 | en | multi | 1 | yes | 311/2001 paragraf-121, 311/2001 paragraf-97 |
| mp-04 | sk | multi | 1 | yes | 311/2001 paragraf-122, 311/2001 paragraf-122b |
| mp-05 | en | multi | 3 | yes | 595/2003 paragraf-15, 595/2003 paragraf-15a, 595/2003 paragraf-5 |
| mp-06 | sk | multi | 1 | yes | 311/2001 paragraf-166, 311/2001 paragraf-168, 311/2001 paragraf-169, 311/2001 paragraf-64, 311/2001 paragraf-68 |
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

- lc-10: U zamestnávateľa, kde sa práca pravidelne vyžaduje v nedeľu, možno v kolektívnej zmluve alebo pracovnej zmluve dohodnúť nižšiu sumu, najmenej však 90 % minimálnej mzdy za hodinu [1]. - The source states that for the employment contract, this is only possible if the employer has no trade union organization and employed fewer than 20 employees as of Dec 31 of the previous year. The answer omits these restrictive conditions.
- cc-04: The cited source [14] does not contain information about the time period required for usucapion.
- tl-04: Po skončení konania o dedičstve môžu v živnosti pokračovať tie osoby, ktoré nadobudli majetkový podiel používaný na prevádzkovanie živnosti, ak do šiestich mesiacov od skončenia konania o dedičstve získajú vlastné živnostenské oprávnenie [1]. (Zdroj [1] v § 13 ods. 5 stanovuje, že ak do šiestich mesiacov nezískajú vlastné živnostenské oprávnenie, nemôžu ďalej živnosť prevádzkovať, teda povinnosť získať vlastné oprávnenie je podmienkou pre ďalšie prevádzkovanie, nie súčasťou popisu, za akých podmienok môžu pokračovať – napríklad ak sú podmienky splnené, môžu pokračovať už skôr; navyše, zdroj [1] v § 13 ods. 6 uvádza výnimku pre pozostalého manžela, ktorý môže pokračovať aj po tejto lehote na základe oprávnenia poručiteľa.)
- cp-04: The source does not state that the restriction on contacting/harassing the consumer during weekends and nights can be waived by the consumer's prior express consent. According to § 13 (1) of the source, the requirement for prior express consent only applies to "personal visits" to the consumer's home or workplace, whereas the restriction on contacting/harassing during weekends/nights is stated as an absolute rule without a mentioned exception for consent.
- cp-06: "alebo ak ide o tovar predávaný na množstvo (ten sa označuje len jednotkovou cenou)" - Source [1] § 6 (1) hovorí, že pri tovare predávanom na množstvo sa neoznačuje predajná cena, ale tovar musí byť označený jednotkovou cenou. Toto však nie je výnimka z povinnosti označiť tovar jednotkovou cenou, ako naznačuje veta v odpovedi, ale spôsob označenia tohto typu tovaru.
- it-03: V období od 1. júla 2021 do 31. decembra 2021 je suma daňového bonusu 50 eur mesačne, ak dieťa dovŕšilo 15 rokov veku a nedovŕšilo 18 rokov veku (táto suma platí pri splnení podmienok podľa § 33 ods. 1) [2]. V období od 1. júla 2021 do 31. decembra 2021 to bolo podľa prechodných ustanovení inak (§ 52zzj), avšak pre deti vo veku 15 až 18 rokov platí štandardná úprava § 33 ods. 1 písm. a) vo výške 50 eur mesačne [2].
- it-03: V období od 1. januára 2023 do 31. decembra 2024 je suma daňového bonusu 50 eur mesačne, ak vyživované dieťa dovŕšilo 18 rokov veku [4].
- ev-04: Takéto okamžité skončenie pracovného pomeru musí byť urobené písomne, dôvod sa v ňom musí skutkovo vymedziť
- ev-16: The answer claims that the law includes "removing tree branches extending onto their property in an inconsiderate manner or at an inappropriate time of year" as an example of something a neighbor must refrain from, but the cited source [1] specifies that the owner must refrain from removing branches in an inconsiderate or inappropriate way, it does not explicitly list the mere presence of hanging branches or leaves as prohibited activities or as a basis for the restriction mentioned.
- ev-16: The term "popchok" is not found in the source; the source uses the term "popolčekom" (ash/fly ash).
- ev-17: Zmluva uzavretá maloletým, ktorá nezodpovedá týmto kritériám, nemusí byť platná. - Zdroj [1] definuje rozsah spôsobilosti maloletých, ale explicitne nerieši následky (platnosť/neplatnosť) právnych úkonov, ktoré tento rozsah prekračujú.
- ev-20: Zdroj [4] výslovne nespomína "peňažný dar" ani "peniaze" ako predmet, ktorý nie je predmetom dane. Uvádza: "príjem získaný vydaním, darovaním alebo dedením nehnuteľnosti, bytu, nebytového priestoru alebo ich častí... alebo hnuteľnej veci, práva alebo inej majetkovej hodnoty". Hoci je peniaz hnuteľná vec, zdroj priamo neuvádza výslovné oslobodenie "peňažného daru" ako takého, len všeobecne "hnuteľnej veci".
- ev-26: Veta "Ak ide o takúto trojrozmernú rozmnoženinu (napr. pohľadnice s fotografiou sochy), na jej odplatné rozširovanie (predaj) sa výnimka nevzťahuje a súhlas autora je potrebný" nie je podporená zdrojmi, pretože zdroj [5] ods. 2 sa vzťahuje na "hmotnú trojrozmernú rozmnoženinu diela", pričom pohľadnica s fotografiou (dvojrozmerná) do tejto kategórie podľa znenia zákona nespadá.
- mp-02: Zdroj [1] v ustanovení § 621 ods. 3 explicitne neuvádza lehotu 24 mesiacov, ale odkazuje na § 619 ods. 1 až 4. Zdroj [11] síce uvádza 24-mesačnú lehotu, ale v kontexte celkovej odpovede je tvrdenie, že práva možno uplatniť "najneskôr do uplynutia 24 mesiacov od prevzatia veci" podložené oboma zdrojmi ([1] a [11]), pričom zdroj [1] túto konkrétnu lehotu priamo neobsahuje.
- mp-05: The sources do not provide a general, universal percentage or amount of income that is tax-free for an employee, but they specify various tax-free income items (such as certain employment benefits under § 5 ods. 7) and independent deductions like the non-taxable part of the tax base (§ 11).
