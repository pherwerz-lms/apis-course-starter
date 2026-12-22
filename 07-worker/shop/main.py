from fastapi import FastAPI

from shop.errors import add_error_handlers
from shop.routers import auth, customers, jobs, reports

app = FastAPI(title="Kemi's Phone Repairs")
add_error_handlers(app)
app.include_router(auth.router)
app.include_router(customers.router)
app.include_router(jobs.router)
app.include_router(reports.router)
