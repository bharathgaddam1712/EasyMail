"""
Legal Email Assistant - Main Module

This module provides the main interface for analyzing legal emails
and drafting appropriate replies.
"""

from typing import Dict
from analysis_module import analyze_email
from drafting_module import draft_reply


def analyze_email_function(email_text: str) -> Dict:
    """
    Analyze a raw email and return structured JSON output.

    This is Part 1 of the Legal Email Assistant.

    Args:
        email_text: The raw email text to analyze

    Returns:
        Dictionary containing structured analysis with the following keys:
        - intent: The intent of the email
        - primary_topic: Primary legal topic
        - parties: Dictionary with 'client' and 'counterparty'
        - agreement_reference: Dictionary with 'type' and 'date'
        - questions: List of legal questions asked
        - requested_due_date: Requested response due date
        - urgency_level: Urgency level (low, medium, high)

    Example:
        >>> email = "Subject: Termination of Services..."
        >>> result = analyze_email_function(email)
        >>> print(result['intent'])
        'legal_advice_request'
    """
    return analyze_email(email_text)


def draft_reply_function(
    email_text: str, analysis: Dict, contract_text: str
) -> str:
    """
    Draft a professional legal reply email.

    This is Part 2 of the Legal Email Assistant.

    Args:
        email_text: The original email text
        analysis: The JSON analysis from analyze_email_function
        contract_text: The contract snippet text

    Returns:
        The drafted reply email as a string

    Example:
        >>> email = "Subject: Termination of Services..."
        >>> analysis = analyze_email_function(email)
        >>> contract = "Clause 9 – Termination for Cause..."
        >>> reply = draft_reply_function(email, analysis, contract)
        >>> print(reply)
        'Dear Ms. Sharma,...'
    """
    return draft_reply(email_text, analysis, contract_text)


# Main execution example
if __name__ == "__main__":
    # Sample email from the assignment
    sample_email = """Subject: Termination of Services under MSA

Dear Counsel,

We refer to the Master Services Agreement dated 10 March 2023 between Acme Technologies Pvt. Ltd. ("Acme") and Brightwave Solutions LLP ("Brightwave").

Due to ongoing performance issues and repeated delays in delivery, we are considering termination of the Agreement for cause with effect from 1 December 2025.

Please confirm:

1. Whether we are contractually entitled to terminate for cause on the basis of repeated delays in delivery;

2. The minimum notice period required.

We would appreciate your advice by 18 November 2025.

Regards,

Priya Sharma
Legal Manager, Acme Technologies Pvt. Ltd."""

    # Contract snippet
    contract_snippet = """Clause 9 – Termination for Cause

9.1 Either Party may terminate this Agreement for cause upon thirty (30) days' written notice if the other Party commits a material breach.

9.2 Repeated failure to meet delivery timelines constitutes a material breach.

Clause 10 – Notice

10.1 All notices shall be given in writing and shall be effective upon receipt.

10.2 For termination, minimum thirty (30) days' prior written notice is required."""

    print("=" * 80)
    print("LEGAL EMAIL ASSISTANT - DEMONSTRATION")
    print("=" * 80)

    # Part 1: Analyze the email
    print("\n[PART 1] Analyzing Email...")
    print("-" * 80)
    analysis_result = analyze_email_function(sample_email)
    import json

    print(json.dumps(analysis_result, indent=2))

    # Part 2: Draft the reply
    print("\n[PART 2] Drafting Reply...")
    print("-" * 80)
    reply = draft_reply_function(sample_email, analysis_result, contract_snippet)
    print(reply)

    print("\n" + "=" * 80)
    print("DEMONSTRATION COMPLETE")
    print("=" * 80)

