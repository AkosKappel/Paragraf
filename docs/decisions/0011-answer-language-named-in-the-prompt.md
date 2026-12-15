# 0011: Code detects the question's language and names it in the prompt

*Status: Accepted · Date: 2026-12-15*

## Context

Paragraf answers in Slovak or English, in the language of the question. The instructions said so, but 0.09 of English questions got an English answer: the prompt carries pages of Slovak sources, and `gemini-3.5-flash-lite` followed them.

## Options

- **Repeat the rule after the question:** English 0.24.
- **Let the model name the language in a structured-output field before the answer:** English 0.00. The model labelled most English questions as Slovak.
- **Detect the language in code and end the prompt with "Write the answer in English." (or Slovak):** English 0.97, Slovak 1.00, other metrics unchanged.
- **A language-detection library:** more languages, but a dependency for two languages that a word count tells apart.

## Decision

`language.detect` counts English and Slovak function words, with Slovak letters deciding a tie, and the answer prompt names the result. The eval uses the same function to score answer language.

## Consequences

- Only English and Slovak. Another language is answered in whichever of the two it resembles; a detection library is the upgrade path if the UI accepts more.
- The word lists were checked against the 82 eval questions, all detected correctly. A new question kind may need more words.
