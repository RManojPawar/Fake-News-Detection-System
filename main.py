from preprocessing import load_data
from train import train_model
from evaluate import evaluate_model
from predict import predict_news

X, y = load_data("data/fake_news_data.csv")

models, vectorizer, X_test, y_test = train_model(X, y)
evaluate_model(models, X_test, y_test)

news = "Shocking news: a miracle pill has been discovered that can make people immortal overnight without any scientific proof."

result = predict_news(news)

print("\nPrediction:", result)