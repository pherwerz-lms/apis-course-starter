"""A supplier of parts whose service needs one second for every answer.

Start it on port 8001: uv run fastapi dev supplier.py --port 8001
"""

import asyncio

from fastapi import FastAPI, HTTPException

app = FastAPI()
PRICES = {"screen": 18000, "battery": 9500, "port": 4500}


@app.get("/prices/{part}")
async def read_price(part: str) -> dict:
    await asyncio.sleep(1)
    if part not in PRICES:
        raise HTTPException(status_code=404, detail=f"We do not sell {part}")
    return {"part": part, "price": PRICES[part]}
