r"""
 __  __                           _
|  \/  | ___ _ __ ___   ___  _ __(_)
| |\/| |/ _ \ '_ ` _ \ / _ \| '__| |
| |  | |  __/ | | | | | (_) | |  | |
|_|  |_|\___|_| |_| |_|\___/|_|  |_|
                  perfectam memoriam
                       memorilabs.ai
"""

import copy
import time

from memori._config import Config
from memori._utils import bytes_to_json
from memori.llm._base import BaseInvoke
from memori.llm._utils import client_is_bedrock
from memori.memory._manager import Manager as MemoryManager


class Iterable:
    """A wrapper for iterable responses from LLM clients."""

    def __init__(self, config: Config, source_iterable):
        """
        Initializes the Iterable.

        Args:
            config (Config): The configuration object.
            source_iterable: The source iterable.
        """
        self.config = config
        self.source_iterable = source_iterable
        self.raw_response = []

    def __getattr__(self, name):
        """Delegates attribute access to the source iterable."""
        return getattr(self.source_iterable, name)

    def configure_invoke(self, invoke: BaseInvoke):
        """
        Configures the invoke instance.

        Args:
            invoke (BaseInvoke): The invoke instance.

        Returns:
            The Iterable instance for method chaining.
        """
        self.invoke = invoke
        return self

    def configure_request(self, kwargs, time_start):
        """
        Configures the request.

        Args:
            kwargs (dict): The keyword arguments.
            time_start (float): The start time of the request.

        Returns:
            The Iterable instance for method chaining.
        """
        self._kwargs = kwargs
        self._time_start = time_start

        if client_is_bedrock(self.config.framework.provider, self.config.llm.provider):
            self._kwargs = bytes_to_json(self._kwargs)

        return self

    def __iter__(self):
        """Iterates over the source iterable and records the response."""
        try:
            for raw_event in self.source_iterable:
                if client_is_bedrock(
                    self.config.framework.provider, self.config.llm_provider
                ):
                    self.raw_response.append(bytes_to_json(copy.deepcopy(raw_event)))

                yield raw_event
        finally:
            MemoryManager(self.config).execute(
                self.invoke._format_payload(
                    self.config.framework.provider,
                    self.config.llm.provider,
                    self.config.llm.version,
                    self._time_start,
                    time.time(),
                    self.invoke._format_kwargs(self._kwargs),
                    self.invoke._format_response(self.raw_response),
                )
            )
