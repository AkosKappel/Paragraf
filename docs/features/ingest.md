# Corpus ingestion

`uv run paragraf ingest [108/2024 ...]` loads the laws in `corpus.toml` (all, or the ones named) into the `chunks` table. Run it after changing `corpus.toml`, the parser, or the chunking. After changing the embedding model or its settings, add `--fresh`.

The pinned corpus has 1,575 provisions: Civil Code 687, Labour Code 294, Copyright Act 217, Income Tax Act 186, Trade Licensing Act 131, Consumer Protection Act 60.

## How it works

1. **Download:** each law's pinned version from `static.slov-lex.sk` ([0001](../decisions/0001-slov-lex-static-html-pinned-versions.md)), cached in `backend/data/slovlex/` and never fetched twice.
2. **Parse:** `slovlex.parse_provisions` turns the HTML into one provision per §: the element id (`paragraf-52`), the label (`§ 52`), the heading if the § has one, and the text with its odseky and písmená in order. Footnote markers are dropped, and so are § quoted inside a `citat` block: a law that amends another quotes the amended § (the Consumer Protection Act quotes 65 Civil Code §), and those belong to the other law.
3. **Chunk:** one chunk per §. This is the baseline (spec strategy 1).
4. **Embed:** bge-m3 int8 on the CPU with 4 threads, input truncated at 1,024 tokens ([0003](../decisions/0003-local-bge-m3-no-local-llm.md)). The embedded text starts with the law's name, the § label and the heading, because the body of a § rarely names its law. A provision whose embedded text is already stored keeps its embedding, so only changed and new § are computed; `--fresh` turns this off.
5. **Store:** each law's rows are replaced in one transaction, so a failed run leaves the previous rows in place.

## Updating to new versions of the laws

`uv run paragraf outdated` compares `corpus.toml` with the version lists on Slov-Lex. A weekly workflow (`.github/workflows/laws.yml`) runs it and fails when a law has a newer version in force. Then:

1. Set the new dates in `corpus.toml` and run `uv run paragraf ingest`.
2. Check that the expected § of the eval questions still hold, then run the [eval](evaluation.md) and record it.
3. Deploy the new image and the database together: the version shown and linked comes from `corpus.toml` inside the image.

The model is downloaded on first use into `data/models/` (about 570 MB, set another place with `PARAGRAF_MODEL_DIR`).

## Limits

- Chunks are whole §. A few § run to several thousand words and are truncated for embedding, though the full text is stored and shown to the model.
- Parts of a law outside a § (annexes, transitional notes, footnote texts) are not ingested.
- **Slow:** the first full run took 88 minutes at about four busy cores (about 3 to 4 seconds per §, 2026-12-02). Run it on its own, never in CI. Updating four laws on 2027-01-01 embedded 31 of 594 § and took 4 minutes. Shorter chunks (spec strategy 2) or a lower token limit are the ways to speed it up; see the backlog.
