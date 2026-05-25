from app.services.llm_service import generate_ai_reply

result = generate_ai_reply(
    issue_text="Payment deducted twice",
    category="Billing",
    priority="HIGH"
)

print(result)