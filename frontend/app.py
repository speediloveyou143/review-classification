import streamlit as st
import requests



st.title("movie review classifier")

user_review=st.text_input("write a review...")

button=st.button("submit")

if button:
    data={"review":user_review}
    response=requests.post('http://localhost:5000/predict',json=data)
    result=response.json()
    
    st.title(result["message"])
    st.title(result["score"])
    

col1,col2=st.columns(2)

with col1:
    click1=st.button("Highest")
    if click1:
        response=requests.get('http://localhost:5000/positive')
        data=response.json()
        result=data["data"]
        for i in result:
            st.text(i)
        
        
    
with col2:
    click2=st.button("Lowest")
    if click2:
        response=requests.get('http://localhost:5000/negative')
        data=response.json()
        result=data["data"]
        for i in result:
            st.text(i)
    


    
   

