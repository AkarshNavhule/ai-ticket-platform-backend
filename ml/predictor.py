import joblib

# Load trained model
model = joblib.load(
    "saved_models/ticket_classifier.pkl"
)


def predict_ticket_category(
    issue_text: str
):

    prediction = model.predict([issue_text])

    return prediction[0]