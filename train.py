from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.naive_bayes import MultinomialNB
from sklearn.svm import SVC
from sklearn.ensemble import RandomForestClassifier
import joblib
import os

def train_model(X, y):
    print("Training model...")

    os.makedirs("models", exist_ok=True)

    vectorizer = TfidfVectorizer(
    ngram_range=(1,2),
    max_features=5000,
    min_df=5
)

    X_vector = vectorizer.fit_transform(X)
    X_train, X_test, y_train, y_test = train_test_split(
        X_vector, y,
        test_size=0.2,
        random_state=42,
        stratify=y
    )

    models = {
        "Naive Bayes": MultinomialNB(),
        "Logistic Regression": LogisticRegression(max_iter=200),
        "SVM": SVC(),
        "Random Forest": RandomForestClassifier(n_estimators=200)
    }

    for name, model in models.items():
        print(f"Training {name}...")
        model.fit(X_train, y_train)

   
    joblib.dump(models["Logistic Regression"], "models/model.pkl")
    joblib.dump(vectorizer, "models/vectorizer.pkl")

    return models, vectorizer, X_test, y_test