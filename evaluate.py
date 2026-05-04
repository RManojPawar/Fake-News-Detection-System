import matplotlib.pyplot as plt
from sklearn.metrics import accuracy_score

def evaluate_model(models, X_test, y_test):
    accuracies = {}

    print("\nModel Accuracy:\n")

    for name, model in models.items():
        y_pred = model.predict(X_test)
        acc = accuracy_score(y_test, y_pred)
        accuracies[name] = acc
        print(f"{name}: {acc:.2f}")

    # Graph
    plt.figure()
    plt.bar(accuracies.keys(), accuracies.values())
    plt.title("Model Comparison")
    plt.xlabel("Models")
    plt.ylabel("Accuracy")
    plt.xticks(rotation=30)
    plt.tight_layout()
    plt.show()