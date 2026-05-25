def predict_priority(
    issue_text: str
):

    text = issue_text.lower()

    high_priority_keywords = [
        "payment failed",
        "payment deducted",
        "server down",
        "app crash",
        "data loss",
        "security issue",
        "unable to access"
    ]

    medium_priority_keywords = [
        "slow",
        "delay",
        "error",
        "bug"
    ]

    for keyword in high_priority_keywords:
        if keyword in text:
            return "HIGH"

    for keyword in medium_priority_keywords:
        if keyword in text:
            return "MEDIUM"

    return "LOW"