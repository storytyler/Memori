r"""
 __  __                           _
|  \/  | ___ _ __ ___   ___  _ __(_)
| |\/| |/ _ \ '_ ` _ \ / _ \| '__| |
| |  | |  __/ | | | | | (_) | |  | |
|_|  |_|\___|_| |_| |_|\___/|_|  |_|
                  perfectam memoriam
                       memorilabs.ai
"""

import pyfiglet

from memori._config import Config


class Cli:
    """A helper class for command-line interface (CLI) output."""

    def __init__(self, config: Config):
        """
        Initializes the Cli instance.

        Args:
            config (Config): The configuration object.
        """
        self.config = config

    def banner(self):
        """Prints the Memori banner to the console."""
        self.print(pyfiglet.figlet_format("Memori", font="standard").rstrip())
        self.print(" " * 18 + "perfectam memoriam")
        self.print(" " * 23 + "memorilabs.ai")
        self.print(" " * 30 + "v" + str(self.config.version) + "\n")

    def newline(self):
        """Prints a newline character to the console."""
        self.print("")

    def notice(self, message, ident=0, end=None):
        """
        Prints a notice message to the console.

        Args:
            message (str): The message to print.
            ident (int, optional): The indentation level. Defaults to 0.
            end (str, optional): The ending character. Defaults to None.
        """
        prefix = "+ "
        if ident > 0:
            prefix = ""

        self.print(prefix + " " * (ident * 4) + message, end=end)

    def print(self, message, end=None):
        """
        Prints a message to the console.

        Args:
            message (str): The message to print.
            end (str, optional): The ending character. Defaults to None.
        """
        print(message, end=end, flush=True)
