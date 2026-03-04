from fastapi import FastAPI
from pydantic import BaseModel
from typing import List
from fastapi.middleware.cors import CORSMiddleware

app = FastAPI()
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # allow all origins
    allow_methods=["*"],  # allow all methods (GET, POST, OPTIONS)
    allow_headers=["*"],
)

# Define the input format
class SentimentRequest(BaseModel):
    sentences: List[str]
@app.get("/")
def read_root():
    return {"message": "Sentiment API is running"}
def predict_sentiment(sentence: str) -> str:
    sentence = sentence.lower()

    happy_words = ["love", "great", "amazing", "good", "happy", "excellent"]
    sad_words = ["bad", "terrible", "sad", "hate", "awful", "worst"]

    if any(word in sentence for word in happy_words):
        return "happy"
    elif any(word in sentence for word in sad_words):
        return "sad"
    else:
        return "neutral"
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
