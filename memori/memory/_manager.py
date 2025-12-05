r"""
 __  __                           _
|  \/  | ___ _ __ ___   ___  _ __(_)
| |\/| |/ _ \ '_ ` _ \ / _ \| '__| |
| |  | |  __/ | | | | | (_) | |  | |
|_|  |_|\___|_| |_| |_|\___/|_|  |_|
                  perfectam memoriam
                       memorilabs.ai
"""

import warnings

from memori._config import Config
from memori.memory._writer import Writer


class Manager:
    """A class to manage memory writing."""

    def __init__(self, config: Config):
        """
        Initializes the Manager.

        Args:
            config (Config): The configuration object.
        """
        self.config = config

    def execute(self, payload):
        """
        Executes the memory writing process.

        Args:
            payload (dict): The payload to write to memory.

        Returns:
            The Manager instance for method chaining.
        """
        if self.config.enterprise is True:
            warnings.warn(
                "Memori Enterprise is not available yet.",
                RuntimeWarning,
                stacklevel=2,
            )
            # TODO: Implement enterprise mode
            # from memori.memory._collector import Collector
            # Collector(self.config).fire_and_forget(payload)

        Writer(self.config).execute(payload)

        return self
