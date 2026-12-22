import asyncio
from collections.abc import AsyncIterable

from fastapi import FastAPI
from fastapi.sse import EventSourceResponse
from pydantic import BaseModel

app = FastAPI()
PARTS = ["screen", "touch", "battery", "charging", "speaker", "microphone", "camera", "wifi", "buttons", "case"]


class Step(BaseModel):
    done: int
    of: int
    part: str


# TODO: GET /phone-test sends one Step for each of the PARTS as a server-sent event.
#       done counts from 1 to 10. Wait half a second before each one, with asyncio.sleep.
