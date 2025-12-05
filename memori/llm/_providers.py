r"""
 __  __                           _
|  \/  | ___ _ __ ___   ___  _ __(_)
| |\/| |/ _ \ '_ ` _ \ / _ \| '__| |
| |  | |  __/ | | | | | (_) | |  | |
|_|  |_|\___|_| |_| |_|\___/|_|  |_|
                  perfectam memoriam
                       memorilabs.ai
"""

from memori.llm._base import BaseProvider
from memori.llm._clients import Agno as AgnoMemoriClient
from memori.llm._clients import Anthropic as AnthropicMemoriClient
from memori.llm._clients import Google as GoogleMemoriClient
from memori.llm._clients import LangChain as LangChainMemoriClient
from memori.llm._clients import OpenAi as OpenAiMemoriClient
from memori.llm._clients import PydanticAi as PydanticAiMemoriClient
from memori.llm._clients import XAi as XAiMemoriClient


class Agno(BaseProvider):
    """Provider for Agno models."""

    def register(self, openai_chat=None, claude=None, gemini=None, xai=None):
        """
        Registers and wraps Agno models.

        Args:
            openai_chat: The Agno OpenAI chat model.
            claude: The Agno Claude model.
            gemini: The Agno Gemini model.
            xai: The Agno xAI model.

        Returns:
            The Memori instance for method chaining.
        """
        if self.client is None:
            self.client = AgnoMemoriClient(self.config).register(
                openai_chat=openai_chat,
                claude=claude,
                gemini=gemini,
                xai=xai,
            )

        return self.entity


class Anthropic(BaseProvider):
    """Provider for Anthropic models."""

    def register(self, client):
        """
        Registers and wraps an Anthropic client.

        Args:
            client: The Anthropic client instance.

        Returns:
            The Memori instance for method chaining.
        """
        if self.client is None:
            self.client = AnthropicMemoriClient(self.config).register(client)

        return self.entity


class Google(BaseProvider):
    """Provider for Google models."""

    def register(self, client):
        """
        Registers and wraps a Google client.

        Args:
            client: The Google client instance.

        Returns:
            The Memori instance for method chaining.
        """
        if self.client is None:
            self.client = GoogleMemoriClient(self.config).register(client)

        return self.entity


class LangChain(BaseProvider):
    """Provider for LangChain models."""

    def register(
        self, chatbedrock=None, chatgooglegenai=None, chatopenai=None, chatvertexai=None
    ):
        """
        Registers and wraps LangChain clients.

        Args:
            chatbedrock: The ChatBedrock client instance.
            chatgooglegenai: The ChatGoogleGenerativeAI client instance.
            chatopenai: The ChatOpenAI client instance.
            chatvertexai: The ChatVertexAI client instance.

        Returns:
            The Memori instance for method chaining.
        """
        if self.client is None:
            self.client = LangChainMemoriClient(self.config).register(
                chatbedrock=chatbedrock,
                chatgooglegenai=chatgooglegenai,
                chatopenai=chatopenai,
                chatvertexai=chatvertexai,
            )

        return self.entity


class OpenAi(BaseProvider):
    """Provider for OpenAI models."""

    def register(self, client, stream=False):
        """
        Registers and wraps an OpenAI client.

        Args:
            client: The OpenAI client instance.
            stream (bool, optional): Whether to use streaming. Defaults to False.

        Returns:
            The Memori instance for method chaining.
        """
        if self.client is None:
            self.client = OpenAiMemoriClient(self.config).register(
                client, stream=stream
            )

        return self.entity


class PydanticAi(BaseProvider):
    """Provider for PydanticAI models."""

    def register(self, client):
        """
        Registers and wraps a PydanticAI client.

        Args:
            client: The PydanticAI client instance.

        Returns:
            The Memori instance for method chaining.
        """
        if self.client is None:
            self.client = PydanticAiMemoriClient(self.config).register(client)

        return self.entity


class XAi(BaseProvider):
    """Provider for xAI models."""

    def register(self, client, stream=False):
        """
        Registers and wraps an xAI client.

        Args:
            client: The xAI client instance.
            stream (bool, optional): Whether to use streaming. Defaults to False.

        Returns:
            The Memori instance for method chaining.
        """
        if self.client is None:
            self.client = XAiMemoriClient(self.config).register(client, stream=stream)

        return self.entity
