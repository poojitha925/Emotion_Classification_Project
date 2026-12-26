# 😊 AI-Based Emotion Classification Using NLP and Machine Learning

An end-to-end Machine Learning web application that predicts human emotions from text using Natural Language Processing (NLP), TF-IDF Vectorization, and Logistic Regression.

Users can enter a sentence and receive a predicted emotion along with a confidence score through an interactive Streamlit web interface.

## 🚀 Live Demo

**Try the application:** https://emotionclassificationproject-bxegxieam5pdjsybw78tx3.streamlit.app/

## 📌 Project Overview

Understanding emotions expressed through text is an important application of Natural Language Processing.

This project uses a supervised machine learning approach to classify text into six different emotion categories.

The application takes user-input text, converts it into numerical features using TF-IDF, and passes those features to a trained Logistic Regression model for emotion prediction.

## 🎯 Emotions Classified

The model predicts one of the following six emotions:

- 😊 Joy
- 😢 Sadness
- ❤️ Love
- 😡 Anger
- 😨 Fear
- 😲 Surprise

## 🛠️ Technologies Used

| Technology | Purpose |
|---|---|
| Python | Programming language |
| Pandas & NumPy | Data handling |
| Scikit-learn | Machine Learning |
| TF-IDF Vectorizer | Text feature extraction |
| Logistic Regression | Emotion classification |
| NLTK | Text preprocessing |
| Streamlit | Web application interface |
| Pickle | Saving trained model and vectorizer |
| Git & GitHub | Version control and project hosting |

## ⚙️ Machine Learning Workflow

The project follows these steps:

1. **Dataset Collection:** Loaded the emotion classification dataset.
2. **Text Preprocessing:** Cleaned text data by removing unnecessary characters and applying text preprocessing techniques.
3. **Feature Extraction:** Converted textual data into numerical representations using TF-IDF Vectorization.
4. **Model Training:** Trained machine learning algorithms, including Multinomial Naive Bayes and Logistic Regression.
5. **Model Evaluation:** Compared model performance using accuracy.
6. **Model Selection:** Selected Logistic Regression based on its performance in the experiments.
7. **Model Serialization:** Saved the trained model and TF-IDF vectorizer using Pickle.
8. **Application Development:** Built an interactive web interface using Streamlit.
9. **Deployment:** Deployed the application using Streamlit Community Cloud.

## 💻 Application Features

- Simple and interactive user interface.
- Accepts user-input text.
- Predicts six different emotion categories.
- Displays the predicted emotion with an emoji.
- Shows the model's prediction confidence.
- Accessible through a web browser.

## 📂 Project Structure

```text
Emotion_Classification_Project/
│
├── app.py
├── emotion_model.pkl
├── tfidf_vectorizer.pkl
├── train.txt
├── requirements.txt
└── README.md
```

## 🔧 Installation and Setup

Follow these steps to run the project locally.

**1. Clone the repository**

```bash
git clone https://github.com/poojitha925/Emotion_Classification_Project.git
```

**2. Navigate to the project directory**

```bash
cd Emotion_Classification_Project
```

**3. Install dependencies**

```bash
pip install -r requirements.txt
```

**4. Run the Streamlit application**

```bash
streamlit run app.py
```

**5. Open the local URL**

Streamlit will provide a local URL. Open it in your browser to use the application.

## 🧪 Example

**Input:**

```text
I am feeling very happy today!
```

**Output:**

```text
Predicted Emotion: Joy 😊
Confidence: Displayed by the model
```

*Note: Predictions depend on the patterns learned from the training dataset. Some sentences may be incorrectly classified.*

## 📊 Model Limitations

- Predictions depend on the quality and diversity of the training dataset.
- Similar emotions may overlap in natural language.
- The model may not correctly understand sarcasm, context, or complex expressions.
- Prediction confidence does not guarantee prediction correctness.

## 🔮 Future Improvements

- Improve classification performance through hyperparameter tuning.
- Experiment with advanced NLP models such as BERT.
- Expand and improve the training dataset.
- Enhance the user interface and user experience.
- Add prediction history and emotion visualization.

## 👩‍💻 Author

**Deva Poojitha**

Artificial Intelligence Student

- GitHub: https://github.com/poojitha925
- Project Repository: https://github.com/poojitha925/Emotion_Classification_Project

---

⭐ If you find this project interesting, consider giving the repository a star!

**Built with Python, NLP, Machine Learning, and Streamlit.**
