import joblib
from flask import Flask,jsonify,request
import numpy as np


app=Flask(__name__)

model=joblib.load("src/category/category_classifier_SVC_randomsearch_1.joblib")
encoder=joblib.load("src/category/label_binarizer.joblib")

@app.route("/")

def home():
    return "category classifier running!!!!"

@app.route("/predict",methods=["POST"])

def predict():

    try:

        data=request.get_json()

        if not data or "text" not in data:

            return jsonify({
                "error":"Data is not available for prediction",
                "status":400
            })

        email_text=data["text"]
        probablity=model.predict_proba([email_text])[0]

        threshold=0.3

        final_prob=(probablity>=threshold).astype(int)

        if final_prob.sum()==0:

            final_prob[np.argmax(probablity)]=1

        pred_name=encoder.inverse_transform(final_prob.reshape(1,-1))

        return jsonify({
            "email": email_text,
            "prediction": pred_name[0]}),200

    except Exception as e:
        return jsonify({
            "error":str(e),
            "status":500
        })

if __name__=="__main__":
    app.run(debug=True,port=5002)





