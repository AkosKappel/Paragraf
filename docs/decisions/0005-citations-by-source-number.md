# 0005: The model cites sources by number and code checks them

*Status: Accepted · Date: 2026-12-02*

## Context

Every claim must cite a provision that was actually retrieved. Models invent plausible citations ("§ 52 ods. 3") when asked to write them out.

## Options

- **The model writes citations as text:** natural, but needs parsing and can name provisions that were never in the prompt.
- **The model returns (law, element id) pairs:** checkable, but long ids are easy to copy wrong.
- **The model returns the numbers of the sources it was given:** short, and checking is a set lookup.

## Decision

Sources in the prompt are numbered `[1]` to `[k]`. The structured output has `supported`, `answer` with inline `[n]` markers, and `sources` as a list of numbers. Code drops numbers outside 1 to k. If nothing is left, or `supported` is false, the reply is "not found".

*2027-01-01:* the model sometimes fills `sources` but writes no marker (24 of 500 cached answers). Code then appends one marker with all of them, for example `[1, 5]`. A prompt change was not tried: the instructions already ask for a marker behind every claim, and a check in code always holds.

## Consequences

- An answer can never cite a provision that was not retrieved, so faithfulness can be checked against exactly what the model saw.
- Citation precision and recall in the eval compare the mapped (law, element id) pairs with the expected ones.
