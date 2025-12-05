r"""
 __  __                           _
|  \/  | ___ _ __ ___   ___  _ __(_)
| |\/| |/ _ \ '_ ` _ \ / _ \| '__| |
| |  | |  __/ | | | | | (_) | |  | |
|_|  |_|\___|_| |_| |_|\___/|_|  |_|
                  perfectam memoriam
                       memorilabs.ai
"""

from collections.abc import Callable
from typing import Any

from memori.llm._base import BaseClient, BaseLlmAdaptor


class Registry:
    """A registry for LLM clients and adapters."""

    _clients: dict[Callable[[Any], bool], type[BaseClient]] = {}
    _adapters: dict[Callable[[str | None, str | None], bool], type[BaseLlmAdaptor]] = {}

    @classmethod
    def register_client(cls, matcher: Callable[[Any], bool]):
        """
        Registers a client class with a matcher function.

        Args:
            matcher (Callable[[Any], bool]): A function that returns True if
                the client class should be used for the given client object.

        Returns:
            A decorator that registers the client class.
        """

        def decorator(client_class: type[BaseClient]):
            cls._clients[matcher] = client_class
            return client_class

        return decorator

    @classmethod
    def register_adapter(cls, matcher: Callable[[str | None, str | None], bool]):
        """
        Registers an adapter class with a matcher function.

        Args:
            matcher (Callable[[str | None, str | None], bool]): A function that
                returns True if the adapter class should be used for the given
                provider and title.

        Returns:
            A decorator that registers the adapter class.
        """

        def decorator(adapter_class: type[BaseLlmAdaptor]):
            cls._adapters[matcher] = adapter_class
            return adapter_class

        return decorator

    def client(self, client_obj: Any, config) -> BaseClient:
        """
        Finds and returns a client class for the given client object.

        Args:
            client_obj (Any): The client object.
            config: The configuration object.

        Returns:
            An instance of the matching client class.

        Raises:
            RuntimeError: If no matching client class is found.
        """
        for matcher, client_class in self._clients.items():
            if matcher(client_obj):
                return client_class(config)

        raise RuntimeError(
            f"Unsupported LLM client type: {type(client_obj).__module__}.{type(client_obj).__name__}"
        )

    def adapter(self, provider: str | None, title: str | None) -> BaseLlmAdaptor:
        """
        Finds and returns an adapter class for the given provider and title.

        Args:
            provider (str | None): The framework provider.
            title (str | None): The LLM provider.

        Returns:
            An instance of the matching adapter class.

        Raises:
            RuntimeError: If no matching adapter class is found.
        """
        for matcher, adapter_class in self._adapters.items():
            if matcher(provider, title):
                return adapter_class()

        raise RuntimeError(
            f"Unsupported LLM provider: framework={provider}, llm={title}"
        )
