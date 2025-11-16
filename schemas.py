"""Pydantic schemas for email analysis output."""

from pydantic import BaseModel, Field
from typing import List, Optional


class Parties(BaseModel):
    """Parties involved in the legal matter."""

    client: str = Field(description="The client party name")
    counterparty: str = Field(description="The counterparty party name")


class AgreementReference(BaseModel):
    """Reference to a legal agreement."""

    type: str = Field(description="Type of agreement (e.g., Master Services Agreement)")
    date: str = Field(description="Date of the agreement")


class EmailAnalysis(BaseModel):
    """Structured analysis of a legal email."""

    intent: str = Field(description="The intent of the email (e.g., legal_advice_request)")
    primary_topic: str = Field(description="Primary legal topic (e.g., termination_for_cause)")
    parties: Parties = Field(description="Parties involved in the matter")
    agreement_reference: AgreementReference = Field(description="Reference to the agreement")
    questions: List[str] = Field(description="List of legal questions asked")
    requested_due_date: Optional[str] = Field(
        default=None, description="Requested response due date"
    )
    urgency_level: str = Field(
        description="Urgency level: low, medium, high", default="medium"
    )

