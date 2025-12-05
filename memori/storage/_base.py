r"""
 __  __                           _
|  \/  | ___ _ __ ___   ___  _ __(_)
| |\/| |/ _ \ '_ ` _ \ / _ \| '__| |
| |  | |  __/ | | | | | (_) | |  | |
|_|  |_|\___|_| |_| |_|\___/|_|  |_|
                  perfectam memoriam
                       memorilabs.ai
"""


class BaseStorageAdapter:
    """Base class for storage adapters."""

    def __init__(self, conn):
        """Initializes the adapter with a connection factory."""
        if not callable(conn):
            raise TypeError("conn must be a callable")
        self.conn = conn()

    def close(self):
        """Closes the connection."""
        if self.conn is not None:
            if hasattr(self.conn, "close"):
                self.conn.close()
            self.conn = None

    def commit(self):
        """Commits the current transaction."""
        raise NotImplementedError

    def execute(self, *args, **kwargs):
        """Executes a command."""
        raise NotImplementedError

    def flush(self):
        """Flushes the current transaction."""
        raise NotImplementedError

    def get_dialect(self):
        """Returns the dialect of the database."""
        raise NotImplementedError

    def rollback(self):
        """Rolls back the current transaction."""
        raise NotImplementedError


class BaseConversation:
    """Base class for conversation data access objects."""

    def __init__(self, conn: BaseStorageAdapter):
        """Initializes the DAO with a storage adapter."""
        self.conn = conn

    def create(self, session_id: int, timeout_minutes: int):
        """Creates a new conversation."""
        raise NotImplementedError

    def update(self, id: int, summary: str):
        """Updates a conversation with a summary."""
        raise NotImplementedError

    def read(self, id: int) -> dict | None:
        """Reads a conversation by ID."""
        raise NotImplementedError


class BaseConversationMessage:
    """Base class for conversation message data access objects."""

    def __init__(self, conn: BaseStorageAdapter):
        """Initializes the DAO with a storage adapter."""
        self.conn = conn

    def create(self, conversation_id: int, role: str, type: str, content: str):
        """Creates a new conversation message."""
        raise NotImplementedError


class BaseConversationMessages:
    """Base class for conversation messages data access objects."""

    def __init__(self, conn: BaseStorageAdapter):
        """Initializes the DAO with a storage adapter."""
        self.conn = conn

    def read(self, conversation_id: int):
        """Reads all messages for a given conversation."""
        raise NotImplementedError


class BaseKnowledgeGraph:
    """Base class for knowledge graph data access objects."""

    def __init__(self, conn: BaseStorageAdapter):
        """Initializes the DAO with a storage adapter."""
        self.conn = conn

    def create(self, entity_id: int, semantic_triples: list):
        """Creates new knowledge graph entries."""
        raise NotImplementedError


class BaseEntity:
    """Base class for entity data access objects."""

    def __init__(self, conn: BaseStorageAdapter):
        """Initializes the DAO with a storage adapter."""
        self.conn = conn

    def create(self, external_id: str):
        """Creates a new entity."""
        raise NotImplementedError


class BaseEntityFact:
    """Base class for entity fact data access objects."""

    def __init__(self, conn: BaseStorageAdapter):
        """Initializes the DAO with a storage adapter."""
        self.conn = conn

    def create(self, entity_id: int, facts: list, fact_embeddings: list | None = None):
        """Creates new entity facts."""
        raise NotImplementedError

    def get_embeddings(self, entity_id: int, limit: int = 1000):
        """Gets all embeddings for a given entity."""
        raise NotImplementedError

    def get_facts_by_ids(self, fact_ids: list[int]):
        """Gets all facts for a given list of fact IDs."""
        raise NotImplementedError


class BaseProcess:
    """Base class for process data access objects."""

    def __init__(self, conn: BaseStorageAdapter):
        """Initializes the DAO with a storage adapter."""
        self.conn = conn

    def create(self, external_id: str):
        """Creates a new process."""
        raise NotImplementedError


class BaseProcessAttribute:
    """Base class for process attribute data access objects."""

    def __init__(self, conn: BaseStorageAdapter):
        """Initializes the DAO with a storage adapter."""
        self.conn = conn

    def create(self, process_id: int, attributes: list):
        """Creates new process attributes."""
        raise NotImplementedError


class BaseSession:
    """Base class for session data access objects."""

    def __init__(self, conn: BaseStorageAdapter):
        """Initializes the DAO with a storage adapter."""
        self.conn = conn

    def create(self, uuid: str, entity_id: int, process_id: int):
        """Creates a new session."""
        raise NotImplementedError


class BaseSchema:
    """Base class for schema management."""

    def __init__(self, conn: BaseStorageAdapter):
        """Initializes the schema manager with a storage adapter."""
        self.conn = conn


class BaseSchemaVersion:
    """Base class for schema version data access objects."""

    def __init__(self, conn: BaseStorageAdapter):
        """Initializes the DAO with a storage adapter."""
        self.conn = conn

    def create(self, num: int):
        """Creates a new schema version."""
        raise NotImplementedError

    def delete(self):
        """Deletes the schema version."""
        raise NotImplementedError

    def read(self):
        """Reads the schema version."""
        raise NotImplementedError
