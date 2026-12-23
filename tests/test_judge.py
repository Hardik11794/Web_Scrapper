from web_scrapper.judge import number_summaries


def test_number_summaries_hides_model_names():
    result = number_summaries({"model-a": "First", "model-b": "Second"})

    assert result == "Summary 1:\nFirst\n\nSummary 2:\nSecond"
