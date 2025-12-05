r"""
 _  __                           _
|  \/  | ___ _ __ ___   ___  _ __(_)
| |\/| |/ _ \ '_ ` _ \ / _ \| '__| |
| |  | |  __/ | | | | | (_) | |  | |
|_|  |_|\___|_| |_| |_|\___/|_|  |_|
                 perfectam memoriam
                      memorilabs.ai
"""


class QuotaExceededError(Exception):
    """
    Custom exception raised when the API quota has been exceeded.

    This exception is raised when a request to the Memori API fails due to
    the IP address or API key exceeding its allocated quota.

    Attributes:
        message (str): The error message associated with the exception.
    """

    def __init__(
        self,
        message=(
            "your IP address is over quota; register for an API key now: "
            + "https://app.memorilabs.ai/signup"
        ),
    ):
        """
        Initializes the QuotaExceededError instance.

        Args:
            message (str, optional): The error message. Defaults to a
                standard quota exceeded message.
        """
        self.message = message
        super().__init__(self.message)
