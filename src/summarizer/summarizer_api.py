from flask import Flask,request,jsonify
from email_summarization import summ_model


app=Flask(__name__)

@app.route("/")

def home(message="Running!!!!!!"):

    return message

@app.route("/predict",methods=["POST"])

def summarize():

    try:

        data=request.get_json(silent=True)

        if not data or not data.get("text"):

            return jsonify({
                "error":"Somethig Went Wrong"
            }),400

        email_text=data["text"]

        model_summ=summ_model(email_text)

        return jsonify({
            "Email":email_text,
            "Summary":model_summ
        }),200

    except Exception as e:

        return jsonify({
            "error":str(e)
        }),400

if __name__=="__main__":

    app.run(debug=True,port=5006)
