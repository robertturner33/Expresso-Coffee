class BadRequest(ValueError):
    """Raised when a validation or business rule check fails (400)."""
    pass


class NotFound(ValueError):
    """Raised when a resource cannot be found (404)."""
    pass


class Conflict(ValueError):
    """Raised when a unique or business constraint is violated (409)."""
    pass

class UnprocessableEntity(ValueError):
    """Raised when the request is well-formed but cannot be processed (422)."""
    pass