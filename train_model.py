import pandas as pd
import numpy as np
import joblib

from sklearn.model_selection import train_test_split
from sklearn.ensemble import RandomForestClassifier
from sklearn.metrics import accuracy_score, classification_report, confusion_matrix

print("Loading dataset...")

# Load dataset
data = pd.read_csv("phishing.csv")

print("Dataset shape:", data.shape)

# Replace -1 with 0 (phishing dataset usually uses -1 and 1)
data = data.replace(-1, 0)

# Features and target
X = data.iloc[:, :-1]
y = data.iloc[:, -1]

print("Splitting dataset...")

# Train-test split
X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training model...")

# Train model
model = RandomForestClassifier(n_estimators=100, random_state=42)
model.fit(X_train, y_train)

print("Making predictions...")

# Predictions
y_pred = model.predict(X_test)

print("\n========= RESULTS =========")

print("Accuracy:", accuracy_score(y_test, y_pred))
print("\nConfusion Matrix:\n", confusion_matrix(y_test, y_pred))
print("\nClassification Report:\n", classification_report(y_test, y_pred))

# Save model
joblib.dump(model, "phishing_model.pkl")

print("\nModel saved successfully!")