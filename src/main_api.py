from flask import Flask,request,jsonify
import joblib

spam_model=joblib.load("src/spam/multi_nomial_1.joblib")
priority_model=joblib.load("src/priority/log_reg_1_priority.joblib")
category_model=joblib.load("src/category/category_classifier_SVC_randomsearch_1.joblib")
phishing_model=joblib.load("src/phishing/multi_nomial_1_phishing.joblib")

app=Flask(__name__)
