from pydantic_ai.exceptions import ModelAPIError

from paragraf.rewrite import Query, rewrite_or_none


def test_rewrite_returns_the_query_text():
    def model(prompt, output_type, instructions):
        assert output_type is Query
        return Query(text="nález veci")

    assert rewrite_or_none("I found a wallet.", model) == "nález veci"


def test_failed_rewrite_searches_with_the_question_only():
    def failing(prompt, output_type, instructions):
        raise ModelAPIError("test-model", "503 busy")

    assert rewrite_or_none("I found a wallet.", failing) is None
