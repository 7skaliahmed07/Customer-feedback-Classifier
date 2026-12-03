from src.llm_client import ask_llm
from src.schemas import FeedbackClassification


def classify_feedback(feedback):

    prompt = f"""
    You are a customer support analyst.

    Classify the following customer feedback.

    Rules:
    - Identify the overall sentiment.
    - Select the main category.
    - Assign priority based on urgency and potential customer impact.
    - Write a short summary.
    - Set human_review to true when human intervention is needed.

    Customer feedback:
    {feedback}
    """

    response = ask_llm(prompt)

    # Validate the JSON response against our Pydantic schema
    classification = FeedbackClassification.model_validate_json(response)

    return classification