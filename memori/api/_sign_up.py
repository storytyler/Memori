r"""
 __  __                           _
|  \/  | ___ _ __ ___   ___  _ __(_)
| |\/| |/ _ \ '_ ` _ \ / _ \| '__| |
| |  | |  __/ | | | | | (_) | |  | |
|_|  |_|\___|_| |_| |_|\___/|_|  |_|
                  perfectam memoriam
                       memorilabs.ai
"""

import sys

from requests.exceptions import HTTPError

from memori._config import Config
from memori._network import Api


class Manager:
    """A class to manage the user sign-up process."""

    def __init__(self, config: Config):
        """
        Initializes the Manager instance.

        Args:
            config (Config): The configuration object.
        """
        self.config = config

    def execute(self):
        """
        Executes the sign-up process.

        This method sends a POST request to the API to create a new user
        account with the provided email address.
        """
        try:
            response = Api(self.config).post("sdk/account", {"email": sys.argv[2]})
            print(response.get("content", "You're all set! We sent you an email."))
        except HTTPError as e:
            if e.response.status_code != 422:
                raise

            print(f'The email you provided "{sys.argv[2]}" is not valid.')

        print("")

    def usage(self):
        """Prints the usage instructions for the sign-up command."""
        print("python -m memori sign-up <email_address>")
