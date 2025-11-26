class RequestError(Exception):
    """Raised when a validation or business rule check fails (400)."""

    def __init__(self, status_code: int, message: str = "Bad request.") -> None:
        self.status_code = status_code
        self.message = message
        super().__init__(message)


class BadRequestError(RequestError):
    """Raised when a validation or business rule check fails (400)."""

    def __init__(self, message: str = "Bad request.") -> None:
        super().__init__(status_code=400, message=message)


class UnprocessableEntityError(RequestError):
    """Raised when the request is well-formed but cannot be processed (422)."""

    def __init__(self, message: str = "The request could not be processed.") -> None:
        super().__init__(message=message, status_code=422)


class DBError(Exception):
    """Raised when a database connection or query fails."""

    def __init__(self, message: str = "A database error occured.") -> None:
        self.status_code = 500
        super().__init__(message)


class DBConnectionError(DBError):
    """Raised when a database connection or creation fails."""

    def __init__(self, error: str = "Could not connect to database.") -> None:
        self.status_code = 500
        super().__init__(error)


class ORMError(RequestError, DBError):
    """Raised when an operational issue occurs with database queries."""

    def __init__(self, message: str = "An orm related error occured.") -> None:
        super().__init__(message=message, status_code=400)

class NotFoundError(RequestError):
    """Raised when an object is not found in the database."""

    def __init__(self, object: str):
        super().__init__(message=f"{object} was not found.", status_code=404)
