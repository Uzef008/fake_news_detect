import streamlit as st
import pickle

# Load model and vectorizer
model = pickle.load(open("model.pkl", "rb"))
vectorizer = pickle.load(open("vectorizer.pkl", "rb"))

# Page config
st.set_page_config(page_title="Fake News Detector", layout="centered")

# Title
st.title("📰 Fake News Detection App")
st.write("Enter a news article or headline to check if it is Fake or Real")

st.markdown("---")

# Input box
user_input = st.text_area("✍️ Enter News Content Here")

# Predict button
if st.button("Predict"):
    if user_input.strip() != "":
        # Transform input
        text_tfidf = vectorizer.transform([user_input])

        # Prediction
        prediction = model.predict(text_tfidf)[0]
        prob = model.predict_proba(text_tfidf)[0][prediction]

        # Output
        if prediction == 0:
            st.error("❌ Fake News")
        else:
            st.success("✅ Real News")

        st.write(f"Confidence: {prob:.2f}")

    else:
        st.warning("⚠️ Please enter some text")