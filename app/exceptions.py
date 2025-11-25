
class DBError(Exception):
    """Raised when a database connection or query fails."""
    def __init__(self, message:str="A database error occured.") -> None:
            super().__init__(message)

class DBConnectionError(DBError):
    """Raised when a database connection or creation fails."""
    def __init__(self, error:str="Could not connect to database.") -> None:
        super().__init__(error)

class ORMError(DBError):
    """Raised when an operational issue occurs with database queries."""
    def __init__(self, error:str="AN orm related error occured.") -> None:
        super().__init__(error)

class NotFoundError(ORMError):
    """Raised when an object is not found in the database."""
    def __init__(self, object:str):
        super().__init__(f"{object} was not found.")
