
from flask import Flask, request, jsonify
import joblib
import numpy as np
import os
import hmac

from summarizer.summarizer import summarization
from sentiment.sentiment import predict_sentiment

# Load trained models
spam_model = joblib.load("src/spam/multi_nomial_1.joblib")
priority_model = joblib.load("src/priority/log_reg_1_priority.joblib")
category_model = joblib.load("src/category/category_classifier_SVC_randomsearch_1.joblib")
label_binarizer = joblib.load("src/category/label_binarizer.joblib")

def workflow(text_input):

    spam = spam_model.predict([text_input])[0]

    if spam == "spam":
        return {"spam : {spam}"}

    priority = priority_model.predict([text_input])[0]

    probability = category_model.predict_proba([text_input])[0]

    threshold = 0.3

    prediction = (probability >= threshold).astype(int)

    if prediction.sum() == 0:
        prediction[np.argmax(probability)] = 1

    category = label_binarizer.inverse_transform(
        prediction.reshape(1, -1)
    )

    summary = summarization(text_input)
    sentiment = predict_sentiment(text_input)

    return {
        "spam/ham": str(spam),
        "priority": str(priority),
        "category": list(category[0]),
        "summary": summary,
        "sentiment": sentiment
    }


app = Flask(__name__)

API_KEY = os.environ["N8N_API_KEY"]

@app.before_request
def verify_api_key():

    key = request.headers.get("X-API-Key", "")

    if not hmac.compare_digest(
        key.encode(), API_KEY.encode()
    ):
        return jsonify({
            "error": "Unauthorized"
        }), 401

@app.route("/")
def home():
    return "Main API is running successfully!"


@app.route("/predict", methods=["POST"])
def predict():

    try:

        data = request.get_json(silent=True)

        if not isinstance(data, dict):
            return jsonify({
                "status": "Failed",
                "error": "Invalid JSON data"
            }), 400

        text_input = data.get("text")

        if not isinstance(text_input, str) or not text_input.strip():
            return jsonify({
                "status": "Failed",
                "error": "Email text is required"
            }), 400

        result = workflow(text_input)

        return jsonify({
            "status": "Successful",
            "email": text_input,
            "output": result
        }), 200

    except Exception:

        app.logger.exception("Email processing failed")

        return jsonify({
            "status": "Failed",
            "error": "Internal processing error"
        }), 500


if __name__ == "__main__":
    app.run(host="0.0.0.0", debug=False, port=5007)
