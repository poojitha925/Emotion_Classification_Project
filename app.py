import streamlit as st
import pickle
model = pickle.load(open("emotion_model.pkl", "rb"))
vectorizer = pickle.load(open("tfidf_vectorizer.pkl", "rb"))
emotion_labels = {
    0: "sadness",
    5: "joy",
    2: "love",
    1: "anger",
    4: "fear",
    3: "surprise"
}
emotion_emojis = {
    "joy": "😊",
    "sadness": "😢",
    "love": "❤️",
    "anger": "😡",
    "fear": "😨",
    "surprise": "😲"
}
st.sidebar.title("About")

st.sidebar.write("""
This project predicts human emotions from text using:

- Logistic Regression
- TF-IDF Vectorizer
- Streamlit

Dataset: Emotion Classification Dataset
""")
st.title("😊 Emotion Classifier")
st.markdown(
    "### Enter any sentence below and the AI model will predict the emotion."
)
#st.write("Enter a sentence and I will predict the emotion.")
user_input = st.text_area(
    "Enter your sentence",
    placeholder="Example: I am feeling very happy today."
)
if st.button("Predict Emotion", use_container_width=True):
    input_vector = vectorizer.transform([user_input])
    prediction = model.predict(input_vector)
    probabilities = model.predict_proba(input_vector)
    confidence = probabilities[0].max() * 100
    predicted_emotion = emotion_labels[prediction[0]]
    emoji = emotion_emojis[predicted_emotion]
    st.success(f"{emoji} Predicted Emotion: {predicted_emotion.title()}")
    st.info(f"Confidence: {confidence:.2f}%")