"""VADER sentiment analysis model."""
from nltk.sentiment.vader import SentimentIntensityAnalyzer
import nltk
from typing import Dict, List, Union
import logging

logger = logging.getLogger(__name__)

# Download VADER lexicon if not present
try:
    nltk.data.find('sentiment/vader_lexicon.zip')
except LookupError:
    nltk.download('vader_lexicon')

class VaderSentimentAnalyzer:
    """VADER-based sentiment analyzer.

    VADER (Valence Aware Dictionary and sEntiment Reasoner) is a lexicon and 
    rule-based sentiment analysis tool specifically attuned to sentiments 
    expressed in social media.
    """

    def __init__(self, positive_threshold: float = 0.05, negative_threshold: float = -0.05):
        """Initialize VADER analyzer.

        Args:
            positive_threshold: Threshold for positive sentiment
            negative_threshold: Threshold for negative sentiment
        """
        self.analyzer = SentimentIntensityAnalyzer()
        self.positive_threshold = positive_threshold
        self.negative_threshold = negative_threshold
        logger.info("VADER Sentiment Analyzer initialized")

    def analyze(self, text: str) -> Dict:
        """Analyze sentiment of text.

        Args:
            text: Input text to analyze

        Returns:
            Dictionary with sentiment results
        """
        scores = self.analyzer.polarity_scores(text)

        # Determine sentiment label
        compound = scores['compound']
        if compound >= self.positive_threshold:
            sentiment = 'positive'
        elif compound <= self.negative_threshold:
            sentiment = 'negative'
        else:
            sentiment = 'neutral'

        return {
            'text': text[:100] + '...' if len(text) > 100 else text,
            'sentiment': sentiment,
            'score': compound,
            'scores': {
                'positive': scores['pos'],
                'negative': scores['neg'],
                'neutral': scores['neu']
            },
            'confidence': max(scores['pos'], scores['neg'], scores['neu']),
            'model': 'vader'
        }

    def analyze_batch(self, texts: List[str]) -> List[Dict]:
        """Analyze multiple texts.

        Args:
            texts: List of texts to analyze

        Returns:
            List of sentiment results
        """
        return [self.analyze(text) for text in texts]

def main():
    """Example usage."""
    analyzer = VaderSentimentAnalyzer()

    texts = [
        "I absolutely love this product! It's amazing!",
        "This is terrible. Worst purchase ever.",
        "It's okay, nothing special."
    ]

    for text in texts:
        result = analyzer.analyze(text)
        print(f"Text: {result['text']}")
        print(f"Sentiment: {result['sentiment']} (score: {result['score']:.3f})")
        print()

if __name__ == "__main__":
    main()
