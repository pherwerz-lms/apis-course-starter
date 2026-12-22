"""Eight tests for the jobs of the shop."""

import pytest
from fastapi.testclient import TestClient

from shop.models import Customer, Job

Headers = dict[str, str]


def test_without_a_token_nobody_gets_in(client: TestClient) -> None:
    """GET /jobs without headers: 401, and the code in the error is not_logged_in."""
    pytest.fail("not written yet")


def test_staff_add_a_job(client: TestClient, kemi: Headers, amina_customer: Customer) -> None:
    """Kemi sends a laptop for Amina to POST /jobs: 201, and the status of the new job is waiting."""
    pytest.fail("not written yet")


def test_a_fridge_is_refused(client: TestClient, kemi: Headers, amina_customer: Customer) -> None:
    """The same with the device fridge: 422, and the first field in the error is device."""
    pytest.fail("not written yet")


def test_a_job_that_is_not_there(client: TestClient, kemi: Headers) -> None:
    """Kemi asks for job 999999: 404."""
    pytest.fail("not written yet")


def test_amina_reads_her_job(client: TestClient, amina: Headers, job: Job) -> None:
    """Amina asks for the job of the fixture `job`: 200, and the problem is Cracked screen."""
    pytest.fail("not written yet")


def test_chidi_cannot_read_it(client: TestClient, chidi: Headers, job: Job) -> None:
    """Chidi asks for the same job: 404."""
    pytest.fail("not written yet")


def test_a_customer_cannot_change_a_price(client: TestClient, amina: Headers, job: Job) -> None:
    """Amina sends the price 1 to PATCH /jobs/{job.id}: 403."""
    pytest.fail("not written yet")


def test_a_page_has_a_limit(client: TestClient, kemi: Headers, job: Job) -> None:
    """Kemi asks for /jobs?limit=1: the total is 1. For limit=101: 422."""
    pytest.fail("not written yet")
