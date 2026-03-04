from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from fastapi.middleware.cors import CORSMiddleware
import re

app = FastAPI()

# Enable CORS so the grader can reach your API
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins
    allow_methods=["*"],  # allow all methods (GET, POST, OPTIONS)
    allow_headers=["*"],
)

# Define input format
class SentimentRequest(BaseModel):
    sentences: List[str]

# Root endpoint to check API is running
@app.get("/")
def read_root():
    return {"message": "Sentiment API is running"}

# Smarter sentiment predictor
def predict_sentiment(sentence: str) -> str:
    sentence = sentence.lower()
    # Split sentence into words
    words = re.findall(r'\b\w+\b', sentence)

    # Expanded keyword lists
    happy_words = [
        "love", "great", "amazing", "good", "happy", "excellent",
        "fantastic", "awesome", "wonderful", "delighted", "joy", "excited"
    ]
    sad_words = [
        "bad", "terrible", "sad", "hate", "awful", "worst",
        "disappointed", "angry", "upset", "horrible", "depressing"
    ]

    # Count occurrences
    happy_count = sum(word in happy_words for word in words)
    sad_count = sum(word in sad_words for word in words)

    # Decide sentiment
    if happy_count > sad_count:
        return "happy"
    elif sad_count > happy_count:
        return "sad"
    else:
        return "neutral"

# Batch sentiment analysis endpoint
@app.post("/sentiment")
def analyze_sentiment(request: SentimentRequest):
    results = []
    for sentence in request.sentences:
        sentiment = predict_sentiment(sentence)
        results.append({
            "sentence": sentence,
            "sentiment": sentiment
        })
    return {"results": results}
