from fastapi import FastAPI

from data import JOBS

app = FastAPI()

# 1. GET /shop            -> {"name": "Kemi's Phone Repairs", "town": "Lagos"}

# 2. GET /jobs            -> {"jobs": [...]}, the values of JOBS as a list
#    ?status=waiting      -> only the jobs with this status (without it: all)
#    ?limit=2             -> at most so many (without it: 10)

# 3. GET /jobs/{job_id}   -> the job with this number. The number is an int.
