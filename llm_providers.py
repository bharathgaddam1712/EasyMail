"""LLM provider abstraction for OpenAI."""

from config import settings


class LLMProvider:
    """Base class for LLM providers."""
    
    def __init__(self):
        self.llm = None
        self.temperature = 0.1
    
    def invoke(self, prompt) -> str:
        """Invoke the LLM with a prompt."""
        raise NotImplementedError


class OpenAIProvider(LLMProvider):
    """OpenAI provider - Primary and recommended provider."""
    
    def __init__(self):
        try:
            from langchain_openai import ChatOpenAI
            super().__init__()
            if not settings.openai_api_key:
                raise ValueError(
                    "OPENAI_API_KEY not set in .env file. "
                    "Get your API key from: https://platform.openai.com/api-keys"
                )
            self.llm = ChatOpenAI(
                model=settings.openai_model,
                api_key=settings.openai_api_key,
                temperature=0.1,
            )
        except ImportError:
            raise ImportError(
                "langchain-openai not installed. "
                "Install with: pip install langchain-openai"
            )
    
    def invoke(self, prompt) -> str:
        response = self.llm.invoke(prompt)
        return response.content


def get_llm_provider() -> LLMProvider:
    """Get the OpenAI LLM provider."""
    if not settings.openai_api_key:
        raise ValueError(
            "OPENAI_API_KEY not set in .env file. "
            "Get your API key from: https://platform.openai.com/api-keys"
        )
    return OpenAIProvider()
