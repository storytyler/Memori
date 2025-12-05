r"""
 __  __                           _
|  \/  | ___ _ __ ___   ___  _ __(_)
| |\/| |/ _ \ '_ ` _ \ / _ \| '__| |
| |  | |  __/ | | | | | (_) | |  | |
|_|  |_|\___|_| |_| |_|\___/|_|  |_|
                  perfectam memoriam
                       memorilabs.ai
"""

import asyncio
import os

import aiohttp
import requests
from requests.adapters import HTTPAdapter
from urllib3.util.retry import Retry

from memori._config import Config
from memori._exceptions import QuotaExceededError


class Api:
    """A class for interacting with the Memori API."""

    def __init__(self, config: Config):
        """
        Initializes the Api instance.

        Args:
            config (Config): The configuration object.
        """
        self.__x_api_key = "c18b1022-7fe2-42af-ab01-b1f9139184f0"
        self.__base = os.environ.get("MEMORI_API_URL_BASE")
        if self.__base is None:
            self.__x_api_key = "96a7ea3e-11c2-428c-b9ae-5a168363dc80"
            self.__base = "https://api.memorilabs.ai"

        self.config = config

    async def augmentation_async(self, payload: dict) -> dict:
        """
        Sends an asynchronous request to the augmentation endpoint.

        Args:
            payload (dict): The request payload.

        Returns:
            The JSON response from the API.

        Raises:
            QuotaExceededError: If the API quota is exceeded.
        """
        url = self.url("sdk/augmentation")
        headers = self.headers()

        async with aiohttp.ClientSession() as session:
            async with session.post(
                url,
                headers=headers,
                json=payload,
                timeout=aiohttp.ClientTimeout(total=30),
            ) as r:
                if r.status == 429:
                    if self._is_anonymous():
                        try:
                            quota_response = await r.json()
                            message = quota_response.get("message")
                        except Exception:
                            message = None

                        if message:
                            raise QuotaExceededError(message)
                        raise QuotaExceededError()
                    else:
                        return {}

                r.raise_for_status()
                return await r.json()

    def delete(self, route):
        """
        Sends a synchronous DELETE request to the API.

        Args:
            route (str): The API route.

        Returns:
            The JSON response from the API.
        """
        r = self.__session().delete(self.url(route), headers=self.headers())

        r.raise_for_status()

        return r.json()

    def get(self, route):
        """
        Sends a synchronous GET request to the API.

        Args:
            route (str): The API route.

        Returns:
            The JSON response from the API.
        """
        r = self.__session().get(self.url(route), headers=self.headers())

        r.raise_for_status()

        return r.json()

    async def get_async(self, route):
        """
        Sends an asynchronous GET request to the API.

        Args:
            route (str): The API route.

        Returns:
            The JSON response from the API.
        """
        return await self.__request_async("GET", route)

    def patch(self, route, json=None):
        """
        Sends a synchronous PATCH request to the API.

        Args:
            route (str): The API route.
            json (dict, optional): The request payload. Defaults to None.

        Returns:
            The JSON response from the API.
        """
        r = self.__session().patch(self.url(route), headers=self.headers(), json=json)

        r.raise_for_status()

        return r.json()

    async def patch_async(self, route, json=None):
        """
        Sends an asynchronous PATCH request to the API.

        Args:
            route (str): The API route.
            json (dict, optional): The request payload. Defaults to None.

        Returns:
            The JSON response from the API.
        """
        return await self.__request_async("PATCH", route, json=json)

    def post(self, route, json=None):
        """
        Sends a synchronous POST request to the API.

        Args:
            route (str): The API route.
            json (dict, optional): The request payload. Defaults to None.

        Returns:
            The JSON response from the API.
        """
        r = self.__session().post(self.url(route), headers=self.headers(), json=json)

        r.raise_for_status()

        return r.json()

    async def post_async(self, route, json=None):
        """
        Sends an asynchronous POST request to the API.

        Args:
            route (str): The API route.
            json (dict, optional): The request payload. Defaults to None.

        Returns:
            The JSON response from the API.
        """
        return await self.__request_async("POST", route, json=json)

    def headers(self):
        """
        Constructs the request headers.

        Returns:
            A dictionary of request headers.
        """
        headers = {"X-Memori-API-Key": self.__x_api_key}

        api_key = os.environ.get("MEMORI_API_KEY")
        if api_key is not None:
            headers["Authorization"] = f"Bearer {api_key}"

        return headers

    def _is_anonymous(self):
        """
        Checks if the user is anonymous.

        Returns:
            True if the user is anonymous, False otherwise.
        """
        return os.environ.get("MEMORI_API_KEY") is None

    async def __request_async(self, method: str, route: str, json=None):
        """
        Sends an asynchronous request with retries.

        Args:
            method (str): The HTTP method.
            route (str): The API route.
            json (dict, optional): The request payload. Defaults to None.

        Returns:
            The JSON response from the API.
        """
        url = self.url(route)
        headers = self.headers()
        attempts = 0
        max_retries = 5
        backoff_factor = 1

        while True:
            try:
                async with aiohttp.ClientSession() as session:
                    async with session.request(
                        method.upper(),
                        url,
                        headers=headers,
                        json=json,
                        timeout=aiohttp.ClientTimeout(total=30),
                    ) as r:
                        r.raise_for_status()
                        return await r.json()
            except aiohttp.ClientResponseError as e:
                if e.status < 500 or e.status > 599:
                    raise

                if attempts >= max_retries:
                    raise

                sleep = backoff_factor * (2**attempts)
                await asyncio.sleep(sleep)
                attempts += 1
            except Exception:
                if attempts >= max_retries:
                    raise

                sleep = backoff_factor * (2**attempts)
                await asyncio.sleep(sleep)
                attempts += 1

    def __session(self):
        """
        Creates a new requests session with retry logic.

        Returns:
            A requests.Session object.
        """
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
        Constructs the full API URL for a given route.

        Args:
            route (str): The API route.

        Returns:
            The full API URL.
        """
        return f"{self.__base}/v1/{route}"


class _ApiRetryRecoverable(Retry):
    """
    A custom retry class for recoverable API errors.
    """

    def is_retry(self, method, status_code, has_retry_after=False):
        """
        Determines if a request should be retried.

        Args:
            method (str): The HTTP method.
            status_code (int): The HTTP status code.
            has_retry_after (bool, optional): Whether the response includes a
                'Retry-After' header. Defaults to False.

        Returns:
            True if the request should be retried, False otherwise.
        """
        return 500 <= status_code <= 599
