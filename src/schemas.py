from typing import Literal
from pydantic import BaseModel, Field


class FeedbackClassification(BaseModel):

    sentiment: Literal["Positive", "Negative", "Neutral"] = Field(
        description="Overall customer sentiment"
    )

    category: Literal["Delivery", "Payment", "Product", "Support"] = Field(
        description="Main topic of the feedback"
    )

    priority: Literal["Low", "Medium", "High"] = Field(
        description="Urgency of the customer issue"
    )

    summary: str = Field(
        description="Short summary of the customer feedback"
    )

    human_review: bool = Field(
        description="Whether a human support agent should review this feedback"
    )