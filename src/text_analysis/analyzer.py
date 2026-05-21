import json
from langdetect import detect, LangDetectException
from sklearn.feature_extraction.text import TfidfVectorizer


def analyze_text(text: str) -> dict:
    language = _detect_language(text)
    sentiment = _detect_sentiment(text)
    keywords = _extract_keywords(text)
    summary = _make_summary(text)

    return {
        "language": language,
        "sentiment": sentiment,
        "keywords": json.dumps(keywords, ensure_ascii=False),
        "summary": summary
    }


def _detect_language(text: str) -> str:
    try:
        return detect(text)
    except LangDetectException:
        return "unknown"


def _detect_sentiment(text: str) -> str:
    # простая эвристика по ключевым словам
    # в реальном проекте здесь был бы классификатор
    positive_words = {"good", "great", "excellent", "happy", "love",
                      "wonderful", "best", "хорошо", "отлично", "люблю"}
    negative_words = {"bad", "terrible", "awful", "hate", "worst",
                      "horrible", "плохо", "ужасно", "ненавижу"}

    words = set(text.lower().split())
    pos = len(words & positive_words)
    neg = len(words & negative_words)

    if pos > neg:
        return "positive"
    elif neg > pos:
        return "negative"
    else:
        return "neutral"


def _extract_keywords(text: str) -> list[str]:
    # TF-IDF не работает на одном документе, поэтому используем простой подход
    # убираем стоп-слова вручную и берём самые длинные слова как ключевые
    stop_words = {"the", "a", "an", "is", "it", "in", "on", "at", "to",
                  "and", "or", "of", "for", "with", "this", "that",
                  "и", "в", "на", "с", "по", "не", "что", "как"}
    words = text.lower().split()
    filtered = [w.strip(".,!?") for w in words if w not in stop_words and len(w) > 3]
    # убираем дубликаты, сохраняем порядок
    seen = set()
    keywords = []
    for w in filtered:
        if w not in seen:
            seen.add(w)
            keywords.append(w)
    return keywords[:10]  # максимум 10 ключевых слов


def _make_summary(text: str) -> str:
    # берём первые два предложения как резюме
    sentences = [s.strip() for s in text.replace("!", ".").replace("?", ".").split(".") if s.strip()]
    summary = ". ".join(sentences[:2])
    return summary if summary else text[:200]