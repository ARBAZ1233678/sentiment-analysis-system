"""FastAPI application for sentiment analysis."""
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel, Field
from typing import List, Optional
import logging
from models.vader_model import VaderSentimentAnalyzer

# Initialize FastAPI app
app = FastAPI(
    title="Sentiment Analysis API",
    description="Multi-language sentiment analysis with multiple models",
    version="1.0.0"
)

# Configure CORS
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

logger = logging.getLogger(__name__)

# Load default model at startup
vader_analyzer = None

@app.on_event("startup")
async def startup_event():
    """Load models on startup."""
    global vader_analyzer
    vader_analyzer = VaderSentimentAnalyzer()
    logger.info("Models loaded successfully")

# Request/Response Models
class TextInput(BaseModel):
    """Single text input."""
    text: str = Field(..., min_length=1, max_length=5000, description="Text to analyze")
    language: Optional[str] = Field("en", description="Language code (e.g., 'en', 'es')")
    model: Optional[str] = Field("vader", description="Model to use: 'vader' or 'transformer'")

class BatchTextInput(BaseModel):
    """Batch text input."""
    texts: List[str] = Field(..., description="List of texts to analyze")
    model: Optional[str] = Field("vader", description="Model to use")

class SentimentResponse(BaseModel):
    """Sentiment analysis response."""
    text: str
    sentiment: str
    score: float
    confidence: float
    model: str

# Endpoints
@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "message": "Sentiment Analysis API",
        "version": "1.0.0",
        "status": "active"
    }

@app.get("/health")
async def health_check():
    """Health check."""
    return {"status": "healthy", "models_loaded": vader_analyzer is not None}

@app.post("/analyze", response_model=SentimentResponse)
async def analyze_sentiment(input_data: TextInput):
    """Analyze sentiment of single text."""
    if vader_analyzer is None:
        raise HTTPException(status_code=500, detail="Model not loaded")

    try:
        result = vader_analyzer.analyze(input_data.text)
        return SentimentResponse(**result)
    except Exception as e:
        logger.error(f"Analysis error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.post("/analyze/batch")
async def analyze_batch(input_data: BatchTextInput):
    """Analyze sentiment of multiple texts."""
    if vader_analyzer is None:
        raise HTTPException(status_code=500, detail="Model not loaded")

    try:
        results = vader_analyzer.analyze_batch(input_data.texts)
        return {"results": results, "count": len(results)}
    except Exception as e:
        logger.error(f"Batch analysis error: {e}")
        raise HTTPException(status_code=500, detail=str(e))

@app.get("/models")
async def list_models():
    """List available models."""
    return {
        "models": [
            {"name": "vader", "description": "VADER lexicon-based analyzer", "language": "English"},
            {"name": "transformer", "description": "Transformer model", "languages": "Multi-lingual"}
        ]
    }

def main():
    """Run the API server."""
    import uvicorn
    from utils.config import Config

    uvicorn.run(
        "api.app:app",
        host=Config.API_HOST,
        port=Config.API_PORT,
        reload=Config.DEBUG
    )

if __name__ == "__main__":
    main()
