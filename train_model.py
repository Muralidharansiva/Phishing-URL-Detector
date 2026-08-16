import pandas as pd
from features import extract_features
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import (
    accuracy_score,
    precision_score,
    recall_score,
    f1_score,
    confusion_matrix
)
import matplotlib.pyplot as plt
# 1. Load Dataset
data = pd.read_csv("datasets/phishing_urls.csv")
print("Dataset:")
print(data)
print("\nDataset Shape:")
print(data.shape)
print("\nLabel Counts:")
print(data["label"].value_counts())
# 2. Extract Features
features = []
for url in data["url"]:
    feature = extract_features(url)
    features.append(feature)
# Convert extracted features into DataFrame
X = pd.DataFrame(features)
# Target
y = data["label"]
print("\nFeatures:")
print(X)
print("\nTarget:")
print(y)
# 3. Train/Test Split
X_train, X_test, y_train, y_test = train_test_split(
    X,
    y,
    test_size=0.2,
    random_state=42
)
print("\nTraining Data Size:")
print(X_train.shape)
print("\nTesting Data Size:")
print(X_test.shape)
# 4. Logistic Regression
logistic_model = LogisticRegression(
    max_iter=1000
)
logistic_model.fit(
    X_train,
    y_train
)
logistic_predictions = logistic_model.predict(
    X_test
)
# 5. Logistic Regression Evaluation
logistic_accuracy = accuracy_score(
    y_test,
    logistic_predictions
)
logistic_precision = precision_score(
    y_test,
    logistic_predictions,
    zero_division=0
)
logistic_recall = recall_score(
    y_test,
    logistic_predictions,
    zero_division=0
)
logistic_f1 = f1_score(
    y_test,
    logistic_predictions,
    zero_division=0
)
print("\n===================================")
print("LOGISTIC REGRESSION PERFORMANCE")
print("===================================")
print("Accuracy :", logistic_accuracy)
print("Precision:", logistic_precision)
print("Recall   :", logistic_recall)
print("F1 Score :", logistic_f1)
# 6. Random Forest
random_forest = RandomForestClassifier(
    n_estimators=100,
    random_state=42
)
random_forest.fit(
    X_train,
    y_train
)
rf_predictions = random_forest.predict(
    X_test
)
# 7. Random Forest Evaluation
rf_accuracy = accuracy_score(
    y_test,
    rf_predictions
)
rf_precision = precision_score(
    y_test,
    rf_predictions,
    zero_division=0
)
rf_recall = recall_score(
    y_test,
    rf_predictions,
    zero_division=0
)
rf_f1 = f1_score(
    y_test,
    rf_predictions,
    zero_division=0
)
print("\n===================================")
print("RANDOM FOREST PERFORMANCE")
print("===================================")
print("Accuracy :", rf_accuracy)
print("Precision:", rf_precision)
print("Recall   :", rf_recall)
print("F1 Score :", rf_f1)
# 8. Confusion Matrix
cm = confusion_matrix(
    y_test,
    rf_predictions
)
print("\n===================================")
print("RANDOM FOREST CONFUSION MATRIX")
print("===================================")

print(cm)
# 9. Display Confusion Matrix
plt.imshow(cm)

plt.title(
    "Random Forest Confusion Matrix"
)
plt.xlabel(
    "Predicted"
)
plt.ylabel(
    "Actual"
)
plt.xticks(
    [0, 1],
    ["Legitimate", "Phishing"]
)
plt.yticks(
    [0, 1],
    ["Legitimate", "Phishing"]
)
for i in range(2):
    for j in range(2):
        plt.text(
            j,
            i,
            cm[i, j],
            ha="center",
            va="center"
        )
plt.show()
print("\n===================================")
print("MODEL COMPARISON")
print("===================================")
print("\nLogistic Regression")
print("Accuracy :", logistic_accuracy)
print("Precision:", logistic_precision)
print("Recall   :", logistic_recall)
print("F1 Score :", logistic_f1)
print("\nRandom Forest")
print("Accuracy :", rf_accuracy)
print("Precision:", rf_precision)
print("Recall   :", rf_recall)
print("F1 Score :", rf_f1)