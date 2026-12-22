import asyncio

import httpx
from fastapi import FastAPI

app = FastAPI()
client = httpx.AsyncClient(base_url="http://127.0.0.1:8001", timeout=5)
PARTS = ["screen", "battery", "port"]


async def ask_price(part: str) -> int:
    answer = await client.get(f"/prices/{part}")
    answer.raise_for_status()
    return answer.json()["price"]


# TODO: GET /slow   asks for the three prices one after the other
# TODO: GET /fast   asks for all three at once, with asyncio.gather
# Both return {"total": the sum of the three prices}
