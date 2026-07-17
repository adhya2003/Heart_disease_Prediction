import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title="Heart Disease Prediction", page_icon="❤️", layout="wide")
with st.sidebar:
    st.title("Heart Disease Prediction")
    st.image("❤️")
df=pd.read_csv("cleaned_data.csv")
with open("Log_model.joblib", "rb") as file:
    model = joblib.load(file)

with st.container(border=True):
    col1, col2 = st.columns(2)
    with col1:
        age=st.number_input("Age", min_value=1, max_value=120, step=5)
        gender=st.radio("Gender", options=["Male", "Female"],horizontal=True)
        gender = 1 if gender == "Male" else 0
        d={"Typical angina":0,"Atypical angina":1,"Non-anginal pain":2,"Asymptotic":3}
        chest_pain_type=st.selectbox("Chest Pain Type", options=list(d.keys()))
        chest_pain_type=d[chest_pain_type]
        resting_bp=st.number_input("Resting BP",min_value=50, max_value=250, step=10)
        cholesterol=st.number_input("Cholesterol",min_value=50, max_value=600, step=20)
        fbs=st.radio("Fasting Blood Sugar", options=["Yes", "No"],horizontal=True)
        fbs = 1 if fbs == "Yes" else 0
    with col2:
        d1={"Normal":0,"Having ST-T wave abnormality":1,"Left ventricular hypertrophy":2}
        restecg=st.selectbox("Resting ECG", options=list(d1.keys()))
        restecg=d1[restecg]
        max_heart_rate=st.number_input("Max Heart Rate",min_value=50, max_value=250, step=5)
        exang=st.radio("Exercise Induced Angina", options=["Yes", "No"],horizontal=True)
        exang = 1 if exang == "Yes" else 0
        oldpeak=st.number_input("OLDPEAK",min_value=0.0, max_value=10.0, step=1.0)
        d2={"Upsloping":0,"Flat":1,"Downsloping":2}
        slope=st.selectbox("Slope", options=list(d2.keys()))
        slope=d2[slope]
        num_vessels=st.selectbox("Number of Major Vessels", options=[0, 1, 2, 3])
        d3={"Normal":0,"Fixed Defect":1,"Reversable Defect":2}
        thal=st.selectbox("THAL", options=d3.keys())
        thal=d3[thal]
if st.button("Predict"):
    data=[[age,gender,chest_pain_type,resting_bp,cholesterol,fbs,restecg,max_heart_rate,exang,oldpeak,slope,num_vessels,thal]]
    pred=model.predict(data)[0]
    if pred==0:
        st.header("Low Risk of Heart Disease ❤️")
        st.image("heart2.jpeg", width=200)
    else:
        st.header("High Risk of Heart Disease 💔")
        st.image("heart1.jpeg", width=200)
