#!/bin/bash

echo "Starting Sentiment Analysis API..."

# Activate virtual environment if it exists
if [ -d "venv" ]; then
    source venv/bin/activate
fi

# Start server
python src/api/app.py
