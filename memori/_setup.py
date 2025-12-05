r"""
 __  __                           _
|  \/  | ___ _ __ ___   ___  _ __(_)
| |\/| |/ _ \ '_ ` _ \ / _ \| '__| |
| |  | |  __/ | | | | | (_) | |  | |
|_|  |_|\___|_| |_| |_|\___/|_|  |_|
                  perfectam memoriam
                       memorilabs.ai
"""

from sentence_transformers import SentenceTransformer

from memori._cli import Cli
from memori._config import Config


class Manager:
    """A class to manage the setup process."""

    def __init__(self, config: Config):
        """
        Initializes the Manager instance.

        Args:
            config (Config): The configuration object.
        """
        self.config = config

    def execute(self):
        """
        Executes the setup process.

        This method installs the `all-mpnet-base-v2` sentence transformer model,
        which is used for generating embeddings.

        Returns:
            The Manager instance for method chaining.
        """
        cli = Cli(self.config)

        cli.notice("Installing model all-mpnet-base-v2")
        cli.notice("this may take a moment; output to follow:", 1)
        cli.notice("-----")

        SentenceTransformer("all-mpnet-base-v2")

        cli.notice("-----\n")

        return self
