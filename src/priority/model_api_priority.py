from flask import Flask,jsonify,request
import numpy as np
import joblib

app=Flask(__name__)

model=joblib.load("src/priority/log_reg_1_priority.joblib")
@app.route("/")

def home(message="Running!!!!!!!!!"):

    return message

@app.route("/predict",methods=["POST"])

def predict():

    try:

        data=request.get_json()

        if not data and data["text"]:

            return jsonify({
                "error":"Something went wrong.....data unavailable"
            }),400

        email_text=data["text"]
        pred=model.predict([email_text])

        return jsonify({
            "email":email_text,
            "prediction":pred[0]
        })
    except Exception as e:

        return jsonify({
            "error":"Something Went Wrong....."
        }),400


if __name__=="__main__":
    app.run(debug=True,port=5003)