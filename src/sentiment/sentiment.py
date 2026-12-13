from transformers import pipeline

sentiment_pipeline = pipeline(
    "sentiment-analysis",
    model="cardiffnlp/twitter-roberta-base-sentiment-latest",
    device=-1
)

def predict_sentiment(email_text):

    result = sentiment_pipeline(email_text)[0]["label"]

    return result