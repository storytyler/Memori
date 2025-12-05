r"""
 __  __                           _
|  \/  | ___ _ __ ___   ___  _ __(_)
| |\/| |/ _ \ '_ ` _ \ / _ \| '__| |
| |  | |  __/ | | | | | (_) | |  | |
|_|  |_|\___|_| |_| |_|\___/|_|  |_|
                  perfectam memoriam
                       memorilabs.ai
"""

from collections.abc import Callable
from typing import Any

from memori.storage._base import BaseStorageAdapter


class Registry:
    """A registry for storage adapters and drivers."""

    _adapters: dict[Callable[[Any], bool], type[BaseStorageAdapter]] = {}
    _drivers: dict[str, type] = {}

    @classmethod
    def register_adapter(cls, matcher: Callable[[Any], bool]):
        """
        Registers an adapter class with a matcher function.

        Args:
            matcher (Callable[[Any], bool]): A function that returns True if
                the adapter class should be used for the given connection
                object.

        Returns:
            A decorator that registers the adapter class.
        """

        def decorator(adapter_class: type[BaseStorageAdapter]):
            cls._adapters[matcher] = adapter_class
            return adapter_class

        return decorator

    @classmethod
    def register_driver(cls, dialect: str):
        """
        Registers a driver class with a dialect name.

        Args:
            dialect (str): The name of the dialect.

        Returns:
            A decorator that registers the driver class.
        """

        def decorator(driver_class: type):
            cls._drivers[dialect] = driver_class
            return driver_class

        return decorator

    def adapter(self, conn: Any) -> BaseStorageAdapter:
        """
        Finds and returns an adapter class for the given connection object.

        Args:
            conn (Any): The connection object or connection factory.

        Returns:
            An instance of the matching adapter class.

        Raises:
            RuntimeError: If no matching adapter class is found.
        """
        conn_to_check = conn() if callable(conn) else conn

        for matcher, adapter_class in self._adapters.items():
            if matcher(conn_to_check):
                return adapter_class(lambda: conn_to_check)

        raise RuntimeError(
            f"Unsupported database: {type(conn_to_check).__module__}.{type(conn_to_check).__name__}"
        )

    def driver(self, conn: BaseStorageAdapter):
        """
        Finds and returns a driver class for the given adapter.

        Args:
            conn (BaseStorageAdapter): The storage adapter.

        Returns:
            An instance of the matching driver class.

        Raises:
            RuntimeError: If no matching driver class is found.
        """
        dialect = conn.get_dialect()
        if dialect not in self._drivers:
            raise RuntimeError(f"Unsupported database dialect: {dialect}")
        return self._drivers[dialect](conn)
