r"""
 __  __                           _
|  \/  | ___ _ __ ___   ___  _ __(_)
| |\/| |/ _ \ '_ ` _ \ / _ \| '__| |
| |  | |  __/ | | | | | (_) | |  | |
|_|  |_|\___|_| |_| |_|\___/|_|  |_|
                  perfectam memoriam
                       memorilabs.ai
"""

from memori._config import Config
from memori.storage._builder import Builder
from memori.storage._connection import connection_context
from memori.storage._registry import Registry


class Manager:
    """A class for managing storage connections and building the database schema."""

    def __init__(self, config: Config) -> None:
        """
        Initializes the Manager.

        Args:
            config (Config): The configuration object.
        """
        self.adapter = None
        self.config = config
        self.conn_factory = None
        self.driver = None

    @property
    def conn(self):
        """A context manager for handling database connections."""
        return connection_context(self.conn_factory)

    def build(self) -> "Manager":
        """
        Builds or migrates the database schema.

        Returns:
            The Manager instance for method chaining.
        """
        if self.conn_factory is None:
            return self

        Builder(self.config).execute()

        return self

    def start(self, conn) -> "Manager":
        """
        Starts the storage manager with a given connection.

        Args:
            conn: A database connection or connection factory.

        Returns:
            The Manager instance for method chaining.
        """
        if conn is None:
            return self

        if callable(conn):
            self.conn_factory = conn
        else:
            self.conn_factory = lambda: conn

        self.adapter = Registry().adapter(conn)
        self.driver = Registry().driver(self.adapter)

        dialect = self.adapter.get_dialect()
        self.config.storage_config.cockroachdb = dialect == "cockroachdb"

        return self
