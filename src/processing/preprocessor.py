"""Text preprocessing utilities."""
import re
from typing import List
import logging

logger = logging.getLogger(__name__)

class TextPreprocessor:
    """Text preprocessing for sentiment analysis."""

    def __init__(
        self,
        lowercase: bool = True,
        remove_urls: bool = True,
        remove_mentions: bool = True,
        remove_hashtags: bool = False,
        remove_emojis: bool = False
    ):
        """Initialize preprocessor.

        Args:
            lowercase: Convert to lowercase
            remove_urls: Remove URLs
            remove_mentions: Remove @mentions
            remove_hashtags: Remove #hashtags
            remove_emojis: Remove emojis
        """
        self.lowercase = lowercase
        self.remove_urls = remove_urls
        self.remove_mentions = remove_mentions
        self.remove_hashtags = remove_hashtags
        self.remove_emojis = remove_emojis

    def clean(self, text: str) -> str:
        """Clean and preprocess text.

        Args:
            text: Input text

        Returns:
            Cleaned text
        """
        # Remove URLs
        if self.remove_urls:
            text = re.sub(r'http\S+|www\S+|https\S+', '', text, flags=re.MULTILINE)

        # Remove mentions
        if self.remove_mentions:
            text = re.sub(r'@\w+', '', text)

        # Remove hashtags
        if self.remove_hashtags:
            text = re.sub(r'#\w+', '', text)

        # Remove emojis (basic pattern)
        if self.remove_emojis:
            emoji_pattern = re.compile("["
                u"\U0001F600-\U0001F64F"  # emoticons
                u"\U0001F300-\U0001F5FF"  # symbols & pictographs
                u"\U0001F680-\U0001F6FF"  # transport & map symbols
                u"\U0001F1E0-\U0001F1FF"  # flags
                "]+", flags=re.UNICODE)
            text = emoji_pattern.sub(r'', text)

        # Remove extra whitespace
        text = ' '.join(text.split())

        # Lowercase
        if self.lowercase:
            text = text.lower()

        return text.strip()

    def clean_batch(self, texts: List[str]) -> List[str]:
        """Clean multiple texts.

        Args:
            texts: List of texts

        Returns:
            List of cleaned texts
        """
        return [self.clean(text) for text in texts]
