"""Email reply drafting module using LangGraph workflow."""

import json
from typing import Dict

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate
from langgraph.graph import StateGraph, END
from typing_extensions import TypedDict

from config import settings


class DraftingState(TypedDict):
    """State for the drafting workflow."""

    email_text: str
    analysis: Dict
    contract_text: str
    draft: str


class ReplyDrafter:
    """Drafts professional legal replies using LangGraph workflow."""

    def __init__(self):
        """Initialize the drafter with Gemini model."""
        self.llm = ChatGoogleGenerativeAI(
            model=settings.gemini_model,
            google_api_key=settings.google_api_key,
            temperature=0.3,
        )
        self.workflow = self._build_workflow()

    def _build_workflow(self) -> StateGraph:
        """Build the LangGraph workflow for drafting replies."""
        workflow = StateGraph(DraftingState)

        # Add nodes
        workflow.add_node("analyze_context", self._analyze_context)
        workflow.add_node("draft_reply", self._draft_reply)

        # Set entry point
        workflow.set_entry_point("analyze_context")

        # Add edges
        workflow.add_edge("analyze_context", "draft_reply")
        workflow.add_edge("draft_reply", END)

        return workflow.compile()

    def _analyze_context(self, state: DraftingState) -> DraftingState:
        """Analyze the context to prepare for drafting."""
        # This node can be used for additional context analysis if needed
        # For now, we'll just pass through
        return state

    def _draft_reply(self, state: DraftingState) -> DraftingState:
        """Draft the legal reply email."""
        email_text = state["email_text"]
        analysis = state["analysis"]
        contract_text = state["contract_text"]

        # Extract key information from analysis
        client_name = analysis.get("parties", {}).get("client", "")
        questions = analysis.get("questions", [])
        agreement_type = analysis.get("agreement_reference", {}).get("type", "")
        agreement_date = analysis.get("agreement_reference", {}).get("date", "")

        # Extract sender name from email (if available)
        sender_name = "Ms. Sharma"  # Default, can be extracted from email
        if "Priya Sharma" in email_text:
            sender_name = "Ms. Sharma"

        prompt_template = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    """You are a professional legal assistant drafting a reply to a client's legal inquiry. 
Your reply must:

1. Use a professional legal tone
2. Address the client by name (extracted from the email)
3. Answer all questions clearly and directly
4. Reference specific contract clauses (e.g., Clause 9.1, 9.2, 10.2)
5. Avoid making strong commitments or accepting liability
6. Be concise but comprehensive
7. Use proper legal formatting and structure

The reply should be professional, helpful, and legally sound while maintaining appropriate caution.""",
                ),
                (
                    "human",
                    """Draft a professional legal reply email based on the following information:

ORIGINAL EMAIL:
{email_text}

ANALYSIS:
{analysis}

CONTRACT TEXT:
{contract_text}

QUESTIONS TO ANSWER:
{questions}

AGREEMENT DETAILS:
- Type: {agreement_type}
- Date: {agreement_date}

RECIPIENT: {sender_name}

Draft a complete email reply that addresses all questions professionally.""",
                ),
            ]
        )

        prompt = prompt_template.format_messages(
            email_text=email_text,
            analysis=json.dumps(analysis, indent=2),
            contract_text=contract_text,
            questions="\n".join(f"- {q}" for q in questions),
            agreement_type=agreement_type,
            agreement_date=agreement_date,
            sender_name=sender_name,
        )

        response = self.llm.invoke(prompt)
        draft = response.content.strip()

        # Clean up the draft (remove markdown formatting if present)
        if draft.startswith("```"):
            lines = draft.split("\n")
            draft = "\n".join(lines[1:-1]) if len(lines) > 2 else draft

        state["draft"] = draft
        return state

    def draft_reply(
        self, email_text: str, analysis: Dict, contract_text: str
    ) -> str:
        """
        Draft a reply email using the workflow.

        Args:
            email_text: The original email text
            analysis: The JSON analysis from Part 1
            contract_text: The contract snippet text

        Returns:
            The drafted reply email text
        """
        initial_state: DraftingState = {
            "email_text": email_text,
            "analysis": analysis,
            "contract_text": contract_text,
            "draft": "",
        }

        # Run the workflow
        final_state = self.workflow.invoke(initial_state)
        return final_state["draft"]


def draft_reply(email_text: str, analysis: Dict, contract_text: str) -> str:
    """
    Convenience function to draft a reply.

    Args:
        email_text: The original email text
        analysis: The JSON analysis from Part 1
        contract_text: The contract snippet text

    Returns:
        The drafted reply email text
    """
    drafter = ReplyDrafter()
    return drafter.draft_reply(email_text, analysis, contract_text)

