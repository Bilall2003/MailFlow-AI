from flask import Flask, request, jsonify
from sentiment import predict_sentiment

app = Flask(__name__)

@app.route("/")
def home():
    return "Sentiment API running!"

@app.route("/predict", methods=["POST"])
def sentiment():

    data = request.get_json(silent=True)

    if not data or not data.get("text"):
        return jsonify({
            "error": "Email text is required",
            "status": "Failed"
        }), 400

    email_text = data["text"]

    result = predict_sentiment(email_text)

    return jsonify({
        "email": email_text,
        "Sentiment": result["label"],
        "confidence": float(result["score"])
    }), 200

if __name__ == "__main__":
    app.run(debug=True, port=5005)