import streamlit as st
import joblib
import string

# load model
model = joblib.load("model.pkl")
vectorizer = joblib.load("vectorizer.pkl")

def clean_text(text):
    text = text.lower()
    text = text.translate(str.maketrans('', '', string.punctuation))
    return text

def predict(text):
    text = clean_text(text)
    vec = vectorizer.transform([text])
    return model.predict(vec)[0]

st.title("Movie Review Sentiment Analysis")

user_input = st.text_input("Enter your text")

if st.button("Predict"):
    if user_input != "":
        result = predict(user_input)

        if result == 1:
            st.success("Positive 😊")
        else:
            st.error("Negative 😡")
    else:
        st.warning("Please enter some text")