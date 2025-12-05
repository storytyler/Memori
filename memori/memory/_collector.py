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
import os
import pprint
import traceback

import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from memori._config import Config


class Api:
    """A class for interacting with the Memori API."""

    def __init__(self, config: Config):
        """
        Initializes the Api.

        Args:
            config (Config): The configuration object.
        """
        self.__base = os.environ.get("MEMORI_API_URL_BASE")
        if self.__base is None:
            self.__base = "https://api.memorilabs.ai"

        self.config = config

    def get(self, route):
        """
        Sends a GET request to the API.

        Args:
            route (str): The API route.

        Returns:
            The JSON response from the API.
        """
        r = self.__session().get(
            self.url(route), headers={"Authorization": f"Bearer {self.config.api_key}"}
        )

        r.raise_for_status()

        return r.json()

    def patch(self, route, json=None):
        """
        Sends a PATCH request to the API.

        Args:
            route (str): The API route.
            json (dict, optional): The request payload. Defaults to None.

        Returns:
            The JSON response from the API.
        """
        if json is None:
            json = {}
        r = self.__session().patch(
            self.url(route),
            headers={"Authorization": f"Bearer {self.config.api_key}"},
            json=json,
        )

        r.raise_for_status()

        return r.json()

    def post(self, route, json=None):
        """
        Sends a POST request to the API.

        Args:
            route (str): The API route.
            json (dict, optional): The request payload. Defaults to None.

        Returns:
            The JSON response from the API.
        """
        if json is None:
            json = {}
        r = self.__session().post(
            self.url(route),
            headers={"Authorization": f"Bearer {self.config.api_key}"},
            json=json,
        )

        r.raise_for_status()

        return r.json()

    def __session(self):
        """Creates a new requests session with retry logic."""
        adapter = HTTPAdapter(
            max_retries=_ApiRetryRecoverable(
                allowed_methods=["GET", "PATCH", "POST", "PUT", "DELETE"],
                backoff_factor=1,
                raise_on_status=False,
                status=None,
                total=5,
            )
        )

        session = requests.Session()
        session.mount("https://", adapter)
        session.mount("http://", adapter)

        return session

    def url(self, route):
        """
        Constructs the full API URL.

        Args:
            route (str): The API route.

        Returns:
            The full API URL.
        """
        return f"{self.__base}/v1/-/{route}"


class _ApiRetryRecoverable(Retry):
    """A custom retry class for recoverable API errors."""

    def is_retry(self, method, status_code, has_retry_after=False):
        """Determines if a request should be retried."""
        return 500 <= status_code <= 599


class Collector:
    """A class for collecting and sending data to the Memori API."""

    def __init__(self, config: Config):
        """
        Initializes the Collector.

        Args:
            config (Config): The configuration object.
        """
        self.__base = os.environ.get("MEMORI_COLLECTOR_URL_BASE")
        if self.__base is None:
            self.__base = "https://api.memorilabs.ai"

        self.config = config

    def fire_and_forget(self, payload):
        """
        Sends a payload to the API in a fire-and-forget manner.

        Args:
            payload (dict): The payload to send.

        Returns:
            The Collector instance for method chaining.
        """
        if not self.config.is_test_mode():
            try:
                requests.post(
                    f"{self.__base}/rec",
                    json=payload,
                    timeout=self.config.request_secs_timeout,
                )
            except Exception:
                payload["meta"]["fnfg"] = {
                    "exc": traceback.format_exc(),
                    "status": "recovered",
                }

                try:
                    requests.post(
                        f"{self.__base}/rec",
                        json=json.loads(json.dumps(payload, default=str)),
                        timeout=self.config.request_secs_timeout,
                    )
                except Exception:
                    if self.config.raise_final_request_attempt is True:
                        raise
        else:
            pprint.pprint(payload)

        return self
