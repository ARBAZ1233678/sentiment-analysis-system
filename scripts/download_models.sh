#!/bin/bash

echo "Downloading pre-trained models..."

# Download NLTK data
python -c "import nltk; nltk.download('vader_lexicon'); nltk.download('punkt'); nltk.download('stopwords')"

echo "Models downloaded successfully!"
