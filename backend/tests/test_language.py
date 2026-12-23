from paragraf.language import detect


def test_detect():
    assert detect("The probation period can be at most three months [1].") == "en"
    assert detect("Skúšobná doba môže byť najviac tri mesiace [1].") == "sk"
    # An English answer quoting a Slovak term is still English.
    assert detect("The claim is time-barred (premlčanie) after three years [2].") == "en"
    # Short questions with no function words fall back to Slovak letters.
    assert detect("Výpovedná doba?") == "sk"
    assert detect("Notice period?") == "en"
    # Slovak is often typed without its accents.
    assert detect("Mozem vratit tovar kupeny cez internet?") == "sk"
    assert detect("Kolko dni dovolenky mam?") == "sk"


def test_eval_questions_are_detected():
    from paragraf.evaluate import load_questions

    assert all(detect(q.question) == q.lang for q in load_questions())
