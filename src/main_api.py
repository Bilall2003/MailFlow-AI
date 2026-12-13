from flask import Flask,request,jsonify
import joblib
from summarizer.summarizer import summarization
from sentiment.sentiment import predict_sentiment

spam_model=joblib.load("src/spam/multi_nomial_1.joblib")
priority_model=joblib.load("src/priority/log_reg_1_priority.joblib")
category_model=joblib.load("src/category/category_classifier_SVC_randomsearch_1.joblib")

app=Flask(__name__)

@app.route("/")

def home(message="main_api.py is running......."):

    return message

@app.route("/predict", methods=["POST"])

def predict():

    data=request.get_json()

    if not data or data["text"]:

        return jsonify({
            "error":"data not available....",
        }),400

    pr
    


if __name__=="__main__":
    app.run(debug=True,port=5007)
