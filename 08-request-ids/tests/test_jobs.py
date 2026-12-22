"""Eight tests for the jobs of the shop."""

from fastapi.testclient import TestClient

from shop.models import Customer, Job

Headers = dict[str, str]


def test_without_a_token_nobody_gets_in(client: TestClient) -> None:
    answer = client.get("/jobs")
    assert answer.status_code == 401
    assert answer.json()["error"]["code"] == "not_logged_in"


def test_staff_add_a_job(client: TestClient, kemi: Headers, amina_customer: Customer) -> None:
    body = {"customer_id": amina_customer.id, "device": "laptop", "problem": "Will not start"}
    answer = client.post("/jobs", json=body, headers=kemi)
    assert answer.status_code == 201
    assert answer.json()["status"] == "waiting"


def test_a_fridge_is_refused(client: TestClient, kemi: Headers, amina_customer: Customer) -> None:
    body = {"customer_id": amina_customer.id, "device": "fridge", "problem": "Too warm"}
    answer = client.post("/jobs", json=body, headers=kemi)
    assert answer.status_code == 422
    assert answer.json()["error"]["fields"][0]["field"] == "device"


def test_a_job_that_is_not_there(client: TestClient, kemi: Headers) -> None:
    assert client.get("/jobs/999999", headers=kemi).status_code == 404


def test_amina_reads_her_job(client: TestClient, amina: Headers, job: Job) -> None:
    answer = client.get(f"/jobs/{job.id}", headers=amina)
    assert answer.status_code == 200
    assert answer.json()["problem"] == "Cracked screen"


def test_chidi_cannot_read_it(client: TestClient, chidi: Headers, job: Job) -> None:
    assert client.get(f"/jobs/{job.id}", headers=chidi).status_code == 404


def test_a_customer_cannot_change_a_price(client: TestClient, amina: Headers, job: Job) -> None:
    answer = client.patch(f"/jobs/{job.id}", json={"price": 1}, headers=amina)
    assert answer.status_code == 403


def test_a_page_has_a_limit(client: TestClient, kemi: Headers, job: Job) -> None:
    answer = client.get("/jobs?limit=1", headers=kemi)
    assert answer.json()["total"] == 1
    assert client.get("/jobs?limit=101", headers=kemi).status_code == 422
