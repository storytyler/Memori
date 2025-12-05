r"""
 __  __                           _
|  \/  | ___ _ __ ___   ___  _ __(_)
| |\/| |/ _ \ '_ ` _ \ / _ \| '__| |
| |  | |  __/ | | | | | (_) | |  | |
|_|  |_|\___|_| |_| |_|\___/|_|  |_|
                  perfectam memoriam
                       memorilabs.ai
"""

from memori.llm._constants import (
    AGNO_ANTHROPIC_LLM_PROVIDER,
    AGNO_FRAMEWORK_PROVIDER,
    AGNO_GOOGLE_LLM_PROVIDER,
    AGNO_OPENAI_LLM_PROVIDER,
    AGNO_XAI_LLM_PROVIDER,
    ATHROPIC_LLM_PROVIDER,
    GOOGLE_LLM_PROVIDER,
    LANGCHAIN_CHATBEDROCK_LLM_PROVIDER,
    LANGCHAIN_CHATGOOGLEGENAI_LLM_PROVIDER,
    LANGCHAIN_CHATVERTEXAI_LLM_PROVIDER,
    LANGCHAIN_FRAMEWORK_PROVIDER,
    LANGCHAIN_OPENAI_LLM_PROVIDER,
    OPENAI_LLM_PROVIDER,
    XAI_LLM_PROVIDER,
)


def client_is_bedrock(provider, title):
    """Checks if the client is a Bedrock client."""
    return (
        provider_is_langchain(provider) and title == LANGCHAIN_CHATBEDROCK_LLM_PROVIDER
    )


def llm_is_anthropic(provider, title):
    """Checks if the LLM is an Anthropic model."""
    return title == ATHROPIC_LLM_PROVIDER


def llm_is_bedrock(provider, title):
    """Checks if the LLM is a Bedrock model."""
    return (
        provider_is_langchain(provider) and title == LANGCHAIN_CHATBEDROCK_LLM_PROVIDER
    )


def llm_is_google(provider, title):
    """Checks if the LLM is a Google model."""
    return title == GOOGLE_LLM_PROVIDER or (
        provider_is_langchain(provider)
        and title
        in [LANGCHAIN_CHATGOOGLEGENAI_LLM_PROVIDER, LANGCHAIN_CHATVERTEXAI_LLM_PROVIDER]
    )


def llm_is_openai(provider, title):
    """Checks if the LLM is an OpenAI model."""
    return title == OPENAI_LLM_PROVIDER or (
        provider_is_langchain(provider) and title == LANGCHAIN_OPENAI_LLM_PROVIDER
    )


def llm_is_xai(provider, title):
    """Checks if the LLM is an xAI model."""
    return title == XAI_LLM_PROVIDER


def agno_is_anthropic(provider, title):
    """Checks if the Agno model is an Anthropic model."""
    return provider_is_agno(provider) and title == AGNO_ANTHROPIC_LLM_PROVIDER


def agno_is_google(provider, title):
    """Checks if the Agno model is a Google model."""
    return provider_is_agno(provider) and title == AGNO_GOOGLE_LLM_PROVIDER


def agno_is_openai(provider, title):
    """Checks if the Agno model is an OpenAI model."""
    return provider_is_agno(provider) and title == AGNO_OPENAI_LLM_PROVIDER


def agno_is_xai(provider, title):
    """Checks if the Agno model is an xAI model."""
    return provider_is_agno(provider) and title == AGNO_XAI_LLM_PROVIDER


def provider_is_agno(provider):
    """Checks if the provider is Agno."""
    return provider == AGNO_FRAMEWORK_PROVIDER


def provider_is_langchain(provider):
    """Checks if the provider is LangChain."""
    return provider == LANGCHAIN_FRAMEWORK_PROVIDER
