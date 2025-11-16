"""Test suite for the Legal Email Assistant."""

import pytest
from email_assistant import analyze_email_function, draft_reply_function


# Sample email from assignment
SAMPLE_EMAIL = """Subject: Termination of Services under MSA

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

# Contract snippet from assignment
CONTRACT_SNIPPET = """Clause 9 – Termination for Cause

9.1 Either Party may terminate this Agreement for cause upon thirty (30) days' written notice if the other Party commits a material breach.

9.2 Repeated failure to meet delivery timelines constitutes a material breach.

Clause 10 – Notice

10.1 All notices shall be given in writing and shall be effective upon receipt.

10.2 For termination, minimum thirty (30) days' prior written notice is required."""


class TestEmailAnalysis:
    """Test cases for email analysis functionality."""

    def test_analyze_email_returns_dict(self):
        """Test that analyze_email returns a dictionary."""
        result = analyze_email_function(SAMPLE_EMAIL)
        assert isinstance(result, dict)

    def test_analyze_email_has_required_fields(self):
        """Test that analysis contains all required fields."""
        result = analyze_email_function(SAMPLE_EMAIL)

        required_fields = [
            "intent",
            "primary_topic",
            "parties",
            "agreement_reference",
            "questions",
            "urgency_level",
        ]

        for field in required_fields:
            assert field in result, f"Missing required field: {field}"

    def test_parties_structure(self):
        """Test that parties field has correct structure."""
        result = analyze_email_function(SAMPLE_EMAIL)
        assert "parties" in result
        assert "client" in result["parties"]
        assert "counterparty" in result["parties"]
        assert isinstance(result["parties"]["client"], str)
        assert isinstance(result["parties"]["counterparty"], str)

    def test_agreement_reference_structure(self):
        """Test that agreement_reference has correct structure."""
        result = analyze_email_function(SAMPLE_EMAIL)
        assert "agreement_reference" in result
        assert "type" in result["agreement_reference"]
        assert "date" in result["agreement_reference"]

    def test_questions_is_list(self):
        """Test that questions is a list."""
        result = analyze_email_function(SAMPLE_EMAIL)
        assert isinstance(result["questions"], list)
        assert len(result["questions"]) > 0

    def test_urgency_level_valid(self):
        """Test that urgency_level is one of the valid values."""
        result = analyze_email_function(SAMPLE_EMAIL)
        assert result["urgency_level"] in ["low", "medium", "high"]


class TestDraftReply:
    """Test cases for reply drafting functionality."""

    @pytest.fixture
    def sample_analysis(self):
        """Provide a sample analysis for testing."""
        return analyze_email_function(SAMPLE_EMAIL)

    def test_draft_reply_returns_string(self, sample_analysis):
        """Test that draft_reply returns a string."""
        reply = draft_reply_function(SAMPLE_EMAIL, sample_analysis, CONTRACT_SNIPPET)
        assert isinstance(reply, str)
        assert len(reply) > 0

    def test_draft_reply_contains_sender_name(self, sample_analysis):
        """Test that reply addresses the sender."""
        reply = draft_reply_function(SAMPLE_EMAIL, sample_analysis, CONTRACT_SNIPPET)
        # Should contain some form of address
        assert "Sharma" in reply or "Dear" in reply

    def test_draft_reply_references_clauses(self, sample_analysis):
        """Test that reply references contract clauses."""
        reply = draft_reply_function(SAMPLE_EMAIL, sample_analysis, CONTRACT_SNIPPET)
        # Should reference at least one clause
        assert "Clause" in reply or "9" in reply or "10" in reply

    def test_draft_reply_professional_tone(self, sample_analysis):
        """Test that reply maintains professional tone."""
        reply = draft_reply_function(SAMPLE_EMAIL, sample_analysis, CONTRACT_SNIPPET)
        # Should not contain casual language
        assert "lol" not in reply.lower()
        assert "hey" not in reply.lower()


class TestIntegration:
    """Integration tests for the complete workflow."""

    def test_full_workflow(self):
        """Test the complete workflow from analysis to drafting."""
        # Step 1: Analyze
        analysis = analyze_email_function(SAMPLE_EMAIL)
        assert isinstance(analysis, dict)

        # Step 2: Draft reply
        reply = draft_reply_function(SAMPLE_EMAIL, analysis, CONTRACT_SNIPPET)
        assert isinstance(reply, str)
        assert len(reply) > 0

        # Verify reply addresses the analysis
        assert len(reply) > 100  # Should be substantial


if __name__ == "__main__":
    pytest.main([__file__, "-v"])

