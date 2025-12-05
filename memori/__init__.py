r"""
 __  __                           _
|  \/  | ___ _ __ ___   ___  _ __(_)
| |\/| |/ _ \ '_ ` _ \ / _ \| '__| |
| |  | |  __/ | | | | | (_) | |  | |
|_|  |_|\___|_| |_| |_|\___/|_|  |_|
                  perfectam memoriam
                       memorilabs.ai
"""

import os
from collections.abc import Callable
from typing import Any
from uuid import uuid4

import psycopg

from memori._config import Config
from memori._exceptions import QuotaExceededError
from memori.llm._providers import Agno as LlmProviderAgno
from memori.llm._providers import Anthropic as LlmProviderAnthropic
from memori.llm._providers import Google as LlmProviderGoogle
from memori.llm._providers import LangChain as LlmProviderLangChain
from memori.llm._providers import OpenAi as LlmProviderOpenAi
from memori.llm._providers import PydanticAi as LlmProviderPydanticAi
from memori.llm._providers import XAi as LlmProviderXAi
from memori.memory.augmentation import Manager as AugmentationManager
from memori.memory.recall import Recall
from memori.storage import Manager as StorageManager

__all__ = ["Memori", "QuotaExceededError"]


class Memori:
    """
    The main class for interacting with the Memori platform.

    This class provides a single entry point for configuring and using Memori's
    features, including LLM integrations, memory management, and data storage.

    Args:
        conn (Callable[[], Any] | Any | None): A database connection factory or
            an existing connection object. If None, a default connection will
            be created based on the `MEMORI_COCKROACHDB_CONNECTION_STRING`
            environment variable.
    """

    def __init__(self, conn: Callable[[], Any] | Any | None = None):
        """Initializes the Memori instance."""
        self.config = Config()
        self.config.api_key = os.environ.get("MEMORI_API_KEY", None)
        self.config.enterprise = os.environ.get("MEMORI_ENTERPRISE", "0") == "1"
        self.config.session_id = uuid4()

        if conn is None:
            conn = self._get_default_connection()

        self.config.storage = StorageManager(self.config).start(conn)
        self.config.augmentation = AugmentationManager(self.config).start(conn)

        self.agno = LlmProviderAgno(self)
        self.anthropic = LlmProviderAnthropic(self)
        self.google = LlmProviderGoogle(self)
        self.langchain = LlmProviderLangChain(self)
        self.openai = LlmProviderOpenAi(self)
        self.pydantic_ai = LlmProviderPydanticAi(self)
        self.xai = LlmProviderXAi(self)

    def _get_default_connection(self) -> Callable[[], Any]:
        """
        Creates a default database connection factory.

        This method reads the `MEMORI_COCKROACHDB_CONNECTION_STRING` environment
        variable to create a connection factory for CockroachDB.

        Returns:
            A callable that returns a new database connection.

        Raises:
            RuntimeError: If the environment variable is not set.
        """
        connection_string = os.environ.get("MEMORI_COCKROACHDB_CONNECTION_STRING")
        if connection_string:
            return lambda: psycopg.connect(connection_string)

        raise RuntimeError(
            "No connection factory provided. Either pass 'conn' parameter or set "
            "MEMORI_COCKROACHDB_CONNECTION_STRING environment variable."
        )

    def attribution(self, entity_id=None, process_id=None):
        """
        Sets the attribution for memory tracking.

        Args:
            entity_id (str, optional): The ID of the entity (e.g., user)
                associated with the memory.
            process_id (str, optional): The ID of the process (e.g., agent)
                associated with the memory.

        Returns:
            The Memori instance for method chaining.
        """
        if entity_id is not None:
            entity_id = str(entity_id)

            if len(entity_id) > 100:
                raise RuntimeError("entity_id cannot be greater than 100 characters")

        if process_id is not None:
            process_id = str(process_id)

            if len(process_id) > 100:
                raise RuntimeError("process_id cannot be greater than 100 characters")

        self.config.entity_id = entity_id
        self.config.process_id = process_id

        return self

    def new_session(self):
        """
        Starts a new memory session.

        This method generates a new session ID and clears any cached data from
        the previous session.

        Returns:
            The Memori instance for method chaining.
        """
        self.config.session_id = uuid4()
        self.config.reset_cache()
        return self

    def set_session(self, id):
        """
        Sets the current memory session ID.

        Args:
            id (str): The ID of the session to set.

        Returns:
            The Memori instance for method chaining.
        """
        self.config.session_id = id
        return self

    def recall(self, query: str, limit: int = 5):
        """
        Searches for and retrieves memories.

        This method allows you to search for relevant facts and memories based
        on a query string.

        Args:
            query (str): The search query.
            limit (int, optional): The maximum number of results to return.
                Defaults to 5.

        Returns:
            A list of search results.
        """
        return Recall(self.config).search_facts(query, limit)
