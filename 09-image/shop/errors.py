"""One shape for every error: {"error": {"code": ..., "message": ...}}."""

from fastapi import FastAPI, Request
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from starlette.exceptions import HTTPException

CODES = {401: "not_logged_in", 403: "not_allowed", 404: "not_found", 409: "conflict"}


def on_http_error(request: Request, error: HTTPException) -> JSONResponse:
    body = {"error": {"code": CODES.get(error.status_code, "error"), "message": error.detail}}
    return JSONResponse(body, status_code=error.status_code, headers=error.headers)


def on_invalid(request: Request, error: RequestValidationError) -> JSONResponse:
    fields = [{"field": str(one["loc"][-1]), "message": one["msg"]} for one in error.errors()]
    body = {"error": {"code": "invalid", "message": "Some values are not right", "fields": fields}}
    return JSONResponse(body, status_code=422)


def add_error_handlers(app: FastAPI) -> None:
    app.exception_handler(HTTPException)(on_http_error)
    app.exception_handler(RequestValidationError)(on_invalid)
