"""Email analysis module using LangChain and Gemini."""

from langchain_google_genai import ChatGoogleGenerativeAI
from langchain.prompts import ChatPromptTemplate
from langchain.output_parsers import PydanticOutputParser
from typing import Dict
import json

from schemas import EmailAnalysis
from config import settings


class EmailAnalyzer:
    """Analyzes legal emails and extracts structured information."""

    def __init__(self):
        """Initialize the analyzer with Gemini model."""
        self.llm = ChatGoogleGenerativeAI(
            model=settings.gemini_model,
            google_api_key=settings.google_api_key,
            temperature=0.1,
        )
        self.output_parser = PydanticOutputParser(pydantic_object=EmailAnalysis)

    def analyze_email(self, email_text: str) -> Dict:
        """
        Analyze a raw email and return structured JSON output.

        Args:
            email_text: The raw email text to analyze

        Returns:
            Dictionary containing structured analysis of the email
        """
        prompt_template = ChatPromptTemplate.from_messages(
            [
                (
                    "system",
                    """You are a legal email analysis expert. Your task is to analyze legal emails 
and extract structured information. Extract the following information accurately:

1. Intent: The primary intent of the email (e.g., "legal_advice_request", "contract_termination", etc.)
2. Primary Topic: The main legal topic (e.g., "termination_for_cause", "breach_of_contract", etc.)
3. Parties: Identify the client (sender) and counterparty (other party mentioned)
4. Agreement Reference: Extract the type and date of any agreement mentioned
5. Questions: List all legal questions asked in the email
6. Requested Due Date: Extract any deadline or due date mentioned
7. Urgency Level: Assess urgency as "low", "medium", or "high" based on deadlines and language

Be precise and extract only information that is explicitly stated or clearly implied in the email.
{format_instructions}""",
                ),
                (
                    "human",
                    "Analyze the following email:\n\n{email_text}",
                ),
            ]
        )

        # Format the prompt with instructions
        prompt = prompt_template.format_messages(
            email_text=email_text,
            format_instructions=self.output_parser.get_format_instructions(),
        )

        # Get response from LLM
        response = self.llm.invoke(prompt)

        # Parse the response
        try:
            analysis = self.output_parser.parse(response.content)
            return analysis.model_dump()
        except Exception as e:
            # Fallback: try to extract JSON from response
            try:
                # Try to find JSON in the response
                content = response.content
                if "```json" in content:
                    json_start = content.find("```json") + 7
                    json_end = content.find("```", json_start)
                    content = content[json_start:json_end].strip()
                elif "```" in content:
                    json_start = content.find("```") + 3
                    json_end = content.find("```", json_start)
                    content = content[json_start:json_end].strip()

                parsed = json.loads(content)
                return parsed
            except Exception:
                raise ValueError(
                    f"Failed to parse LLM response: {response.content}. Error: {str(e)}"
                )


def analyze_email(email_text: str) -> Dict:
    """
    Convenience function to analyze an email.

    Args:
        email_text: The raw email text to analyze

    Returns:
        Dictionary containing structured analysis of the email
    """
    analyzer = EmailAnalyzer()
    return analyzer.analyze_email(email_text)

