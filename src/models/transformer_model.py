"""Transformer-based sentiment analysis."""
from transformers import pipeline, AutoTokenizer, AutoModelForSequenceClassification
import torch
from typing import Dict, List
import logging

logger = logging.getLogger(__name__)

class TransformerSentimentAnalyzer:
    """Transformer-based sentiment analyzer using Hugging Face models."""

    def __init__(self, model_name: str = "distilbert-base-multilingual-cased", use_gpu: bool = False):
        """Initialize transformer analyzer.

        Args:
            model_name: Name of the pre-trained model
            use_gpu: Whether to use GPU
        """
        self.model_name = model_name
        self.device = 0 if use_gpu and torch.cuda.is_available() else -1

        try:
            self.pipeline = pipeline(
                "sentiment-analysis",
                model=model_name,
                device=self.device
            )
            logger.info(f"Loaded model: {model_name}")
        except Exception as e:
            logger.warning(f"Failed to load {model_name}, using default")
            self.pipeline = pipeline("sentiment-analysis", device=self.device)

    def analyze(self, text: str) -> Dict:
        """Analyze sentiment.

        Args:
            text: Input text

        Returns:
            Sentiment results
        """
        result = self.pipeline(text[:512])[0]  # Limit to 512 tokens

        return {
            'text': text[:100] + '...' if len(text) > 100 else text,
            'sentiment': result['label'].lower(),
            'score': result['score'],
            'confidence': result['score'],
            'model': 'transformer'
        }

    def analyze_batch(self, texts: List[str]) -> List[Dict]:
        """Analyze multiple texts.

        Args:
            texts: List of texts

        Returns:
            List of results
        """
        # Truncate texts
        truncated = [text[:512] for text in texts]
        results = self.pipeline(truncated)

        return [
            {
                'text': text[:100] + '...' if len(text) > 100 else text,
                'sentiment': res['label'].lower(),
                'score': res['score'],
                'confidence': res['score'],
                'model': 'transformer'
            }
            for text, res in zip(texts, results)
        ]
