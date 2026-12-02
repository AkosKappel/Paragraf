# Vector search

`paragraf search "question" [-k 8]` prints the provisions closest to a question with their cosine similarity. `paragraf ask` uses the same retrieval.

## How it works

1. The question is embedded with bge-m3, the same model as the corpus ([0003](../decisions/0003-local-bge-m3-no-local-llm.md)). bge-m3 needs no query prefix.
2. PostgreSQL returns the `k` nearest chunks by cosine distance (`embedding <=> query`), with an exact scan and no index ([0002](../decisions/0002-postgres-with-pgvector.md)).

Questions in English find Slovak provisions because bge-m3 maps both languages into the same space.

## Limits

- Vector search only. Exact terms such as a § number or a rare word are better served by keyword search, which comes with the hybrid strategy (M3).
- Scores from the int8 model sit in a narrow band (about 0.3 for unrelated and 0.7 for close text), so a fixed score threshold is not a reliable "nothing relevant" signal. The answer step decides that.
- The first call loads the model, which takes a few seconds.
