r"""
 __  __                           _
|  \/  | ___ _ __ ___   ___  _ __(_)
| |\/| |/ _ \ '_ ` _ \ / _ \| '__| |
| |  | |  __/ | | | | | (_) | |  | |
|_|  |_|\___|_| |_| |_|\___/|_|  |_|
                  perfectam memoriam
                       memorilabs.ai
"""

import json
import time

from memori._config import Config
from memori._utils import bytes_to_json
from memori.llm._base import BaseInvoke
from memori.llm._utils import client_is_bedrock
from memori.memory._manager import Manager as MemoryManager


class StreamingBody:
    """A wrapper for streaming responses from LLM clients."""

    def __init__(self, config: Config, source_streaming_body):
        """
        Initializes the StreamingBody.

        Args:
            config (Config): The configuration object.
            source_streaming_body: The source streaming body.
        """
        self.config = config
        self.source_streaming_body = source_streaming_body
        self.raw_response = None

    def __getattr__(self, name):
        """Delegates attribute access to the source streaming body."""
        return getattr(self.source_streaming_body, name)

    def configure_invoke(self, invoke: BaseInvoke):
        """
        Configures the invoke instance.

        Args:
            invoke (BaseInvoke): The invoke instance.

        Returns:
            The StreamingBody instance for method chaining.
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
            The StreamingBody instance for method chaining.
        """
        self._kwargs = kwargs
        self._time_start = time_start

        if client_is_bedrock(self.config.framework.provider, self.config.llm.provider):
            self._kwargs = bytes_to_json(self._kwargs)

        return self

    def read(self, *args, **kwargs):
        """
        Reads from the stream and records the response.

        Returns:
            The data read from the stream.
        """
        data = self.source_streaming_body.read(*args, **kwargs)

        MemoryManager(self.config).execute(
            self.invoke._format_payload(
                self.config.framework.provider,
                self.config.llm.provider,
                self.config.llm.version,
                self._time_start,
                time.time(),
                self.invoke._format_kwargs(self._kwargs),
                self.invoke._format_response(json.loads(data.decode())),
            )
        )

        return data
