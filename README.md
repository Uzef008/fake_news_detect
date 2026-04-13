# 📰 Fake News Detection System

## 📌 Project Overview

This project is a Machine Learning-based system that classifies news articles as **Fake ❌ or Real ✅**.
It uses Natural Language Processing (NLP) techniques and a Logistic Regression model trained on a large dataset of news articles.

---

## 🎯 Objectives

* Detect fake news using text classification
* Apply NLP techniques like TF-IDF vectorization
* Build a machine learning model for binary classification
* Deploy a web application for real-time predictions

---

## 🛠️ Technologies Used

* Python
* Scikit-learn
* Pandas, NumPy
* TF-IDF Vectorizer
* Streamlit (for deployment)

---

## 📂 Dataset

* Dataset used: Fake and Real News Dataset
* Files:

  * `Fake.csv` → Fake news articles
  * `True.csv` → Real news articles
* Combined and labeled for training

---

## 🧠 Model Details

* Algorithm: Logistic Regression
* Text Processing: TF-IDF Vectorization
* Stopwords removed for better performance

---

## 📊 Model Performance

* Accuracy: ~90–95%
* Evaluated using:

  * Accuracy Score
  * Precision, Recall, F1-score

---

## ⚙️ Features

* Accepts user input (news text)
* Predicts whether news is Fake or Real
* Displays confidence score
* Simple and interactive UI using Streamlit

---

## 🚀 How to Run

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Run the app

```bash
streamlit run app.py
```

---

## 📸 Usage

1. Enter news headline or article
2. Click **Predict**
3. View result (Fake ❌ / Real ✅)

---

## 📁 Project Structure

```
project/
│── app.py
│── model.pkl
│── vectorizer.pkl
│── requirements.txt
│── README.md
```

---

## 💡 Future Improvements

* Use deep learning models (LSTM, BERT)
* Add multilingual support
* Deploy on cloud platform
* Improve UI/UX

---

## 🙌 Conclusion

This project demonstrates how NLP and machine learning can be used to tackle real-world problems like misinformation. It provides an end-to-end pipeline from data preprocessing to deployment.

---

## 🙏 Thank You
