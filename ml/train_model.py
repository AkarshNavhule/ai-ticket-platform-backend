import pandas as pd
import joblib

from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline


# Load dataset
df = pd.read_csv("datasets/tickets.csv")

# Features and labels
X = df["issue_text"]
y = df["category"]

# Create pipeline
model = Pipeline([
    ("tfidf", TfidfVectorizer()),
    ("classifier", LogisticRegression())
])

# Train model
model.fit(X, y)

# Save model
joblib.dump(
    model,
    "saved_models/ticket_classifier.pkl"
)

print("Model trained successfully ✅")