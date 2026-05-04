import joblib

def predict_news(text):
    model = joblib.load("models/model.pkl")
    vectorizer = joblib.load("models/vectorizer.pkl")

    text_vector = vectorizer.transform([text])

    prediction = model.predict(text_vector)

    return "Real News" if prediction[0] == 1 else "Fake News"