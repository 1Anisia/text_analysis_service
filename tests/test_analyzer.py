from src.text_analysis.analyzer import (
    analyze_text,
    _detect_language,
    _detect_sentiment,
    _extract_keywords,
    _make_summary
)


def test_detect_language_english():
    assert _detect_language("Hello world this is english text") == "en"


def test_detect_language_unknown():
    assert _detect_language("!!!###@@@") == "unknown"


def test_detect_sentiment_positive():
    assert _detect_sentiment("I love this great wonderful day") == "positive"


def test_detect_sentiment_negative():
    assert _detect_sentiment("I hate this terrible awful day") == "negative"


def test_detect_sentiment_neutral():
    assert _detect_sentiment("The cat sat on the mat") == "neutral"


def test_extract_keywords_returns_list():
    result = _extract_keywords("Python is a great programming language for data science")
    assert isinstance(result, list)


def test_extract_keywords_no_stopwords():
    result = _extract_keywords("Python is a great programming language")
    assert "is" not in result
    assert "a" not in result


def test_extract_keywords_max_ten():
    long_text = "apple banana cherry dragon elderberry fig grape honeydew kiwi lemon mango"
    result = _extract_keywords(long_text)
    assert len(result) <= 10


def test_make_summary_short_text():
    text = "Hello world"
    assert _make_summary(text) == text


def test_analyze_text_returns_all_fields():
    result = analyze_text("I love Python programming")
    assert "language" in result
    assert "sentiment" in result
    assert "keywords" in result
    assert "summary" in result