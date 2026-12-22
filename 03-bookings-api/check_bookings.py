"""Calls your bookings service on port 8000 and prints what works.

Start the service first, in another terminal: uv run fastapi dev
Then: uv run python check_bookings.py
Restart the service before each run, so that its memory is empty.
"""

import sys

import httpx

GOOD = {"name": "Amina Yusuf", "phone": "08005550101"}
passed = failed = 0


def check(title: str, good: bool, got: httpx.Response) -> None:
    global passed, failed
    if good:
        passed += 1
        print(f"pass  {title}")
    else:
        failed += 1
        print(f"FAIL  {title}\n      got {got.status_code} {got.text[:200]}")


def shape(answer: httpx.Response, code: str) -> bool:
    """True if the body is {"error": {"code": ..., "message": ...}}."""
    try:
        error = answer.json()["error"]
        return error["code"] == code and bool(error["message"])
    except (ValueError, KeyError, TypeError):
        return False


with httpx.Client(base_url="http://127.0.0.1:8000", timeout=5) as client:
    try:
        r = client.get("/shop")
    except httpx.ConnectError:
        sys.exit("Nobody answers on port 8000. Start the service first: uv run fastapi dev")
    check(
        "GET /shop gives the name from the settings",
        r.status_code == 200 and r.json() == {"name": "Kemi's Phone Repairs", "max_per_day": 2},
        r,
    )

    r = client.post("/customers", json=GOOD)
    check("POST /customers gives 201 and id 1", r.status_code == 201 and r.json() == {"id": 1, **GOOD}, r)
    r = client.post("/customers", json={**GOOD, "name": "A"})
    check("a name of one letter gives 422", r.status_code == 422, r)
    r = client.post("/customers", json={**GOOD, "phone": "12345"})
    check("a bad phone number gives 422", r.status_code == 422, r)
    r = client.post("/customers", json=GOOD)
    check("the same phone number again gives 409", r.status_code == 409, r)
    r = client.get("/customers/1")
    check("GET /customers/1 gives the customer", r.status_code == 200 and r.json().get("name") == "Amina Yusuf", r)
    r = client.get("/customers/99")
    check("GET /customers/99 gives 404 in the shop's error shape", r.status_code == 404 and shape(r, "not_found"), r)

    day = {"customer_id": 1, "device": "phone", "day": "2027-02-01"}
    r = client.post("/bookings", json=day)
    check("POST /bookings gives 201 and id 1", r.status_code == 201 and r.json() == {"id": 1, **day}, r)
    r = client.post("/bookings", json={**day, "customer_id": 99})
    check("a booking for nobody gives 404", r.status_code == 404 and shape(r, "not_found"), r)
    r = client.post("/bookings", json={**day, "day": "2027-02-07"})
    check("a booking on a Sunday gives 422", r.status_code == 422 and shape(r, "invalid"), r)
    r = client.post("/bookings", json={**day, "device": "fridge"})
    check("a fridge gives 422 in the shop's error shape", r.status_code == 422 and shape(r, "invalid"), r)
    client.post("/bookings", json=day)
    r = client.post("/bookings", json=day)
    check("a third booking on a full day gives 409", r.status_code == 409 and shape(r, "conflict"), r)

print(f"{passed} of {passed + failed} checks passed")
