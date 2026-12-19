from flask import Flask,request,jsonify
import joblib
from summarizer.summarizer import summarization
from sentiment.sentiment import predict_sentiment
import numpy as np

spam_model=joblib.load("src/spam/multi_nomial_1.joblib")
priority_model=joblib.load("src/priority/log_reg_1_priority.joblib")
category_model=joblib.load("src/category/category_classifier_SVC_randomsearch_1.joblib")
label_binarizer=joblib.load("src/category/label_binarizer.joblib")

def workflow(text_input):

    if text_input:

        prediction1=spam_model.predict([text_input])[0]
        prediction2=priority_model.predict([text_input])[0]
        probablity=category_model.predict_proba([text_input])[0]
        
        threshold=0.3

        prediction3=(probablity>=threshold).astype(int)

        if prediction3.sum()==0:

            prediction3[np.argmax(probablity)]=1
        
        pred_name=label_binarizer.inverse_transform(prediction3.reshape(1,-1))

        prediction4=summarization(text_input)
        prediction5=predict_sentiment(text_input)

        return (
            prediction1,
            prediction2,
            pred_name[0],
            prediction4,
            prediction5,
        )

app=Flask(__name__)

@app.route("/")

def home(message="main_api.py is running......."):

    return message

@app.route("/predict", methods=["POST"])

def predict():

    try:

        data=request.get_json()

        if not data or not data.get("text"):

            return jsonify({
                "error":"data not available....",
            }),400

        text_input=data["text"]
        all_in_one_pred=workflow(text_input)

        return jsonify({
            "status":"Successfull",
            "User_input":text_input,
            "Output":all_in_one_pred
        }),200

    except Exception as e:
    
        return jsonify({
            "error":str(e)
        }),400


if __name__=="__main__":
    app.run(debug=True,port=5007)
