
from flask import Flask, request, jsonify
import joblib

app = Flask(__name__)

model = joblib.load("src/spam/multi_nomial_1.joblib")


@app.route("/")
def home():
    return "Manual Spam Prediction API is Running!"


@app.route("/predict", methods=["POST"])
def predict():
    try:
        data = request.get_json()

        if not data or "text" not in data:
            return jsonify({
                "error": "Please provide email text using the 'text' key"
            }), 400

        email_text = data["text"]

        prediction = model.predict([email_text])[0]

        return jsonify({
            "email": email_text,
            "prediction": str(prediction)
        })

    except Exception as e:
        return jsonify({"error": str(e)}), 500


if __name__ == "__main__":
    app.run(debug=True, port=5001)
