from collections.abc import Iterator

from fastapi import Depends, FastAPI

from shop.db import engine
from shop.errors import add_error_handlers
from shop.logs import set_up_logs
from shop.middleware import watch_request
from shop.routers import auth, customers, health, jobs, reports


def close_engine() -> Iterator[None]:
    """Runs once: up to yield when the service starts, and the rest when it stops."""
    yield
    engine.dispose()


set_up_logs()
app = FastAPI(title="Kemi's Phone Repairs", dependencies=[Depends(close_engine, scope="lifespan")])
add_error_handlers(app)
app.middleware("http")(watch_request)
app.include_router(health.router)
app.include_router(auth.router)
app.include_router(customers.router)
app.include_router(jobs.router)
app.include_router(reports.router)
