from flask import Flask,request,jsonify
import pandas as pd 
from xgboost import XGBClassifier
from sklearn.model_selection import train_test_split
from sklearn.metrics import accuracy_score
from sklearn.feature_extraction.text import CountVectorizer
from config.database import db_connect
from models.negative import negative
from models.positive import positive

import joblib


app=Flask(__name__)

db_connect()


data=pd.read_csv('movie_review.csv')
vectorizer=CountVectorizer()

data["tag"]=data["tag"].map({"pos":1,"neg":0})
x=vectorizer.fit_transform(data["text"])
y=data["tag"]


x_train,x_test,y_train,y_test=train_test_split(x,y,test_size=0.3,random_state=30)

model=XGBClassifier(use_label_encoder=False, eval_metric='logloss')
model.fit(x_train,y_train)

joblib.dump(model,'review_analysis.pkl')
joblib.dump(vectorizer,'vector.pkl')

y_predict=model.predict(x_test)

accuracy_score(y_test,y_predict)


@app.route('/predict',methods=["POST"])
def predict():
    data=request.get_json()
    model=joblib.load('review_analysis.pkl')
    vectorizer=joblib.load('vector.pkl')
    text_vector=vectorizer.transform([data["review"]])
    predict=model.predict(text_vector)[0]
    probablity=model.predict_proba(text_vector)[0][predict]
    if predict==1:
        positive(review=data["review"]).save()
        return jsonify({"message":"postive","score":str(probablity)})
    else:
        negative(review=data["review"]).save()
        return jsonify({"message":"negative","score":str(probablity)})
    
@app.route('/positive',methods=["GET"])
def positive_reviews():
    total_positive_reviews=[]
    data=positive.objects()
    for i in data:
        total_positive_reviews.append(i["review"])
        
    
    return jsonify({"message":"all positive reviews are collected","data":total_positive_reviews})


@app.route('/negative',methods=["GET"])
def negative_review():
    total_negative_reviews=[]
    data=negative.objects()
    for i in data:
        total_negative_reviews.append(i["review"])
        
    return jsonify({"message":"all negative reviews are collected","data":total_negative_reviews})
   
        

app.run(debug=True,host='localhost')
