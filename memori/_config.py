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
from concurrent.futures import ThreadPoolExecutor


class Cache:
    """A class to store cached data."""

    def __init__(self):
        """Initializes the Cache instance."""
        self.conversation_id = None
        self.entity_id = None
        self.process_id = None
        self.session_id = None


class Storage:
    """A class to store storage configuration."""

    def __init__(self):
        """Initializes the Storage instance."""
        self.cockroachdb = False


class Config:
    """The main configuration class for Memori."""

    def __init__(self):
        """Initializes the Config instance."""
        self.api_key = None
        self.augmentation = None
        self.cache = Cache()
        self.enterprise = False
        self.llm = Llm()
        self.framework = Framework()
        self.entity_id = None
        self.process_id = None
        self.raise_final_request_attempt = True
        self.recall_embeddings_limit = 1000
        self.recall_facts_limit = 5
        self.recall_relevance_threshold = 0.1
        self.request_backoff_factor = 1
        self.request_num_backoff = 5
        self.request_secs_timeout = 5
        self.session_id = None
        self.session_timeout_minutes = 30
        self.storage = None
        self.storage_config = Storage()
        self.thread_pool_executor = ThreadPoolExecutor(max_workers=15)
        self.version = "3.0.3"

    def is_test_mode(self):
        """
        Checks if the application is running in test mode.

        Returns:
            bool: True if in test mode, False otherwise.
        """
        return os.environ.get("MEMORI_TEST_MODE", None) is not None

    def reset_cache(self):
        """
        Resets the cache to its initial state.

        Returns:
            The Config instance for method chaining.
        """
        self.cache = Cache()
        return self


class Framework:
    """A class to store framework configuration."""

    def __init__(self):
        """Initializes the Framework instance."""
        self.provider = None


class Llm:
    """A class to store LLM configuration."""

    def __init__(self):
        """Initializes the Llm instance."""
        self.provider = None
        self.version = None
