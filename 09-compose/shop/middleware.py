"""What happens around every request: an id, a time, a line in the log."""

import logging
from collections.abc import Awaitable, Callable
from time import perf_counter
from uuid import uuid4

from fastapi import Request, Response
from fastapi.responses import JSONResponse

from shop.logs import request_id

log = logging.getLogger("shop.requests")


async def watch_request(request: Request, call_next: Callable[[Request], Awaitable[Response]]) -> Response:
    request_id.set(uuid4().hex)
    started = perf_counter()
    try:
        response = await call_next(request)
    except Exception:
        log.exception("the service has a bug")
        body = {"error": {"code": "internal", "message": "Something went wrong on our side"}}
        response = JSONResponse(body, status_code=500)
    ms = round((perf_counter() - started) * 1000, 1)
    log.info(
        "request",
        extra={"method": request.method, "path": request.url.path, "status": response.status_code, "ms": ms},
    )
    response.headers["X-Request-ID"] = request_id.get()
    return response
