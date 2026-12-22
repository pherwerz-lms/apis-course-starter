from fastapi import FastAPI

from shop.errors import add_error_handlers
from shop.logs import set_up_logs
from shop.middleware import watch_request
from shop.routers import auth, customers, jobs, reports

set_up_logs()
app = FastAPI(title="Kemi's Phone Repairs")
add_error_handlers(app)
app.middleware("http")(watch_request)
app.include_router(auth.router)
app.include_router(customers.router)
app.include_router(jobs.router)
app.include_router(reports.router)
