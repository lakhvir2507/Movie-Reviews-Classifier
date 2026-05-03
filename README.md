# 🎬 Movie Review Sentiment Analysis App

## 📌 Overview

This project is a Machine Learning web application that analyzes the sentiment of movie reviews and classifies them as **Positive 😊** or **Negative 😡**.

Built using **Python, Streamlit, and NLP techniques**, the app provides a simple interface where users can enter a movie review and instantly get the sentiment prediction.

---

## 🚀 Features

* 🎯 Real-time sentiment prediction
* 🧠 Machine Learning model (trained on movie reviews dataset)
* 🧹 Text preprocessing (lowercase, punctuation removal)
* 🌐 Interactive UI using Streamlit
* ⚡ Fast and lightweight

---

## 🛠️ Tech Stack

* Python
* Streamlit
* Scikit-learn
* Joblib

---

## 📂 Project Structure

```
project/
│── app.py
│── model.pkl
│── vectorizer.pkl
│── requirements.txt
│── README.md
```

---

## ▶️ How to Run

### 1. Clone the repository


### 2. Install dependencies

```
pip install -r requirements.txt
```

### 3. Run the app

```
streamlit run app.py
```

---

## 🧪 Example Inputs

### Positive 😊

> This movie was absolutely amazing, I loved every moment of it

### Negative 😡

> This movie was very boring and a complete waste of time

---

## 📊 How It Works

1. User enters a movie review
2. Text is cleaned (lowercase + punctuation removed)
3. Text is converted into numerical form using vectorizer
4. Trained ML model predicts sentiment
5. Result is displayed on screen

---

## 📌 Future Improvements

* Add Neutral sentiment
* Improve accuracy using advanced NLP (stemming, stopwords)
* Add charts and analytics

---

## 🙌 Author

Lakhvir Singh

---

## ⭐ If you like this project

Give it a star on GitHub!
