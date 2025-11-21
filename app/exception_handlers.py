"""Centralized exception handlers for FastAPI application."""

from fastapi import Request, Response
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import ValidationError

from .exceptions import DBError
from .exceptions import BadRequest, NotFound, Conflict, UnprocessableEntity


async def request_validation_exception_handler(
    request: Request, exc: RequestValidationError
) -> Response:
    """
    Handle FastAPI request validation errors.

    Converts validation errors into a JSON response with a 400 status code.

    Parameters:
        request (Request): The incoming FastAPI request.
        exc (RequestValidationError): The exception instance raised.

    Returns:
        Response: JSONResponse containing the list of validation errors.
    """
    error_details = exc.errors()
    errors = []

    for err in error_details:
        loc = err.get("loc", ())
        field_name = ".".join(str(x) for x in loc)
        msg = err.get("msg", "Invalid request")
        errors.append({"part": field_name, "msg": msg})

    return JSONResponse(
        status_code=400,
        content={"errors": errors},
    )


async def field_validation_exception_handler(
    request: Request, exc: RequestValidationError | ValidationError
) -> Response:
    """
    Handle Pydantic field validation errors.

    Converts field-level validation errors into a JSON response with a 404 status code.

    Parameters:
        request (Request): The incoming FastAPI request.
        exc (RequestValidationError | ValidationError): The exception instance.

    Returns:
        Response: JSONResponse containing field-specific errors.
    """
    error_details = exc.errors()
    errors = []

    for err in error_details:
        loc = err.get("loc", ())
        field_name = ".".join(str(x) for x in loc)
        msg = err.get("msg", "Invalid value")
        errors.append({"field": field_name, "msg": msg})

    return JSONResponse(
        status_code=400,
        content={"errors": errors},
    )


async def orm_exception_handler(request: Request, exc: DBError) -> Response:
    """
    Handle ORM-related exceptions.

    Parameters:
        request (Request): The incoming FastAPI request.
        exc (ORMError): The ORM exception raised.

    Returns:
        Response: JSONResponse with a 404 status code containing the error message.
    """
    return JSONResponse(
        status_code=500,
        content=str(exc),
    )


async def bad_request_handler(request: Request, exc: BadRequest) -> Response:
    return JSONResponse(status_code=400, content={"detail": str(exc)})


async def not_found_handler(request: Request, exc: NotFound) -> Response:
    return JSONResponse(status_code=404, content={"detail": str(exc)})


async def conflict_handler(request: Request, exc: Conflict) -> Response:
    return JSONResponse(status_code=409, content={"detail": str(exc)})


async def unprocessable_entity_handler(
    request: Request, exc: UnprocessableEntity
) -> Response:
    return JSONResponse(status_code=422, content={"detail": str(exc)})


exception_handlers = {
    RequestValidationError: request_validation_exception_handler,
    ValidationError: field_validation_exception_handler,
    DBError: orm_exception_handler,
    BadRequest: bad_request_handler,
    NotFound: not_found_handler,
    Conflict: conflict_handler,
    UnprocessableEntity: unprocessable_entity_handler,
}
