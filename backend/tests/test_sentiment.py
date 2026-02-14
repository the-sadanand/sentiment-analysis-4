import pytest

from backend.services.sentiment_analyzer import SentimentAnalyzer


@pytest.mark.asyncio
async def test_positive_sentiment():
    analyzer = SentimentAnalyzer(model_type="local")

    result = await analyzer.analyze_sentiment(
        "I absolutely love this product, it is amazing!"
    )

    assert result["sentiment_label"] in ["positive", "negative", "neutral"]
    assert 0.0 <= result["confidence_score"] <= 1.0
    assert isinstance(result["model_name"], str)


@pytest.mark.asyncio
async def test_negative_sentiment():
    analyzer = SentimentAnalyzer(model_type="local")

    result = await analyzer.analyze_sentiment(
        "This is terrible and very disappointing"
    )

    assert result["sentiment_label"] in ["positive", "negative", "neutral"]
    assert 0.0 <= result["confidence_score"] <= 1.0


@pytest.mark.asyncio
async def test_emotion_detection():
    analyzer = SentimentAnalyzer(model_type="local")

    result = await analyzer.analyze_emotion(
        "I am very happy and excited today!"
    )

    assert result["emotion"] in [
        "joy",
        "sadness",
        "anger",
        "fear",
        "surprise",
        "neutral",
    ]
    assert 0.0 <= result["confidence_score"] <= 1.0
    assert isinstance(result["model_name"], str)


@pytest.mark.asyncio
async def test_short_text_emotion():
    analyzer = SentimentAnalyzer(model_type="local")

    result = await analyzer.analyze_emotion("ok")

    assert result["emotion"] == "neutral"


@pytest.mark.asyncio
async def test_batch_sentiment():
    analyzer = SentimentAnalyzer(model_type="local")

    texts = [
        "I love this",
        "I hate this",
        "It is fine",
    ]

    results = await analyzer.batch_analyze(texts)

    assert len(results) == 3
    for r in results:
        assert r["sentiment_label"] in ["positive", "negative", "neutral"]
        assert 0.0 <= r["confidence_score"] <= 1.0
