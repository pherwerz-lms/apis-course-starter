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
    # TODO: 1. request_id.set(...) with a new id: uuid4().hex
    #       2. take the time with perf_counter() before and after call_next, in milliseconds
    #       3. log.info("request", extra={...}) with method, path, status and ms
    #       4. put the id into the header X-Request-ID of the response
    return await call_next(request)
