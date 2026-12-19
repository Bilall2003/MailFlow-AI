
from flask import Flask, request, jsonify
import joblib
import os
import hmac

app = Flask(__name__)

API_KEY = os.environ["N8N_API_KEY"]

model = joblib.load("src/spam/multi_nomial_1.joblib")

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
    return "Manual Spam Prediction API is Running!"

@app.route("/predict", methods=["POST"])
def predict():

    try:

        data = request.get_json(silent=True)

        if not isinstance(data, dict) or not isinstance(data.get("text"), str):
            return jsonify({
                "error": "Please provide email text using the 'text' key"
            }), 400

        email_text = data["text"]

        if not email_text.strip():
            return jsonify({
                "error": "Email text cannot be empty"
            }), 400

        prediction = model.predict([email_text])[0]

        return jsonify({
            "email": email_text,
            "prediction": str(prediction)
        }), 200

    except Exception:

        app.logger.exception("Spam prediction failed")

        return jsonify({
            "error": "Internal processing error"
        }), 500


if __name__ == "__main__":
    app.run(
        host="0.0.0.0",
        debug=False,
        port=5001,
        use_reloader=True
    )
