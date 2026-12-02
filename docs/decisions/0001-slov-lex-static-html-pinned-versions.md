# 0001: Corpus from Slov-Lex static HTML, pinned to one version per law

*Status: Accepted · Date: 2026-12-02*

## Context

The corpus is a set of Slovak laws. They have to be accurate, legal to republish, and stable while the evaluation runs, because a law amended between two eval runs would change the numbers for reasons unrelated to the system.

## Options

- **Slov-Lex portal (`www.slov-lex.sk`):** the official source, but a JavaScript app with no documented API.
- **Slov-Lex static site (`static.slov-lex.sk`):** the same consolidated texts as plain HTML, one file per version, with a version index per law. Every provision has a stable element id (`paragraf-5.odsek-1.pismeno-b`), and cross-references are links to those ids.
- **Third-party mirrors (zakonypreludi.sk and similar):** easier HTML in places, but not official and with unclear terms.

## Decision

Download from the static site, one pinned version per law, listed in `corpus.toml`. A citation is the pair (law, element id).

## Consequences

- Law text is not protected by copyright (Act 185/2015, § 5 b), and `www.slov-lex.sk/robots.txt` allows crawling. Downloads are cached in `data/` and fetched once.
- Citations can be checked by exact match in the eval and linked to the official text.
- Moving to a newer version is a deliberate change to `corpus.toml`, followed by a fresh eval run.
- The parser depends on Slov-Lex's markup. If the markup changes, the parser test fails on the next fresh download.
