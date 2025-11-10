from fastapi import Request,Response
from fastapi.encoders import jsonable_encoder
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse


# async def validation_exception_handler(request: Request, exc: RequestValidationError) -> Response:
#     """Handle request validation errors and return a structured JSON response.
#     Args:
#         request (Request): The incoming request that caused the validation error.
#         exc (RequestValidationError): The validation error exception.

#     Returns:
#         JSONResponse: A JSON response with status code 400 and details of the validation errors.
#     """
    # return JSONResponse(
    #     status_code=400,
    #     content=jsonable_encoder({"detail": exc.errors(), "body": exc.body}),
    # )
# exception_handlers = {
#     RequestValidationError: validation_exception_handler
#     }


