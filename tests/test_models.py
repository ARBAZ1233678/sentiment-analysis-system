"""Unit tests for sentiment models."""
import pytest
from src.models.vader_model import VaderSentimentAnalyzer

def test_vader_positive():
    """Test positive sentiment."""
    analyzer = VaderSentimentAnalyzer()
    result = analyzer.analyze("This is great!")
    assert result['sentiment'] == 'positive'

def test_vader_negative():
    """Test negative sentiment."""
    analyzer = VaderSentimentAnalyzer()
    result = analyzer.analyze("This is terrible!")
    assert result['sentiment'] == 'negative'

def test_vader_neutral():
    """Test neutral sentiment."""
    analyzer = VaderSentimentAnalyzer()
    result = analyzer.analyze("This is a table.")
    assert result['sentiment'] == 'neutral'

def test_batch_analysis():
    """Test batch analysis."""
    analyzer = VaderSentimentAnalyzer()
    texts = ["Great!", "Bad!", "Okay."]
    results = analyzer.analyze_batch(texts)
    assert len(results) == 3
