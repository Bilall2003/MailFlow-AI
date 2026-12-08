from flask import Flask,request,jsonify
import joblib
from email_Sentiment.email_sentiment import predict_sentiment
from email_summarizer.email_summarization import summ_models


spam_model=joblib.load("spam/multi_nomial_1.joblib")
priority_model=joblib.load("priority/log_reg_1_priority.joblib")
category_model=joblib.load("category/category_classifier_SVC_randomsearch_1.joblib")
phishing_model=joblib.load("phishing/multi_nomial_1_phishing.joblib")

app=Flask(__name__)
