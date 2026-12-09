from transformers import pipeline

sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="distilbert/distilbert-base-uncased-finetuned-sst-2-english",
    device=-1
)

def predict_sentiment(email_text):

    result = sentiment_pipeline(email_text)[0]

    return result