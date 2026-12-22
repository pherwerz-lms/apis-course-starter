"""What clients send, and what they get back."""

from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, Field

Device = Literal["phone", "tablet", "laptop"]
Status = Literal["waiting", "in progress", "finished"]


class CustomerIn(BaseModel):
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(pattern=r"^0\d{10}$")
    town: str = Field(min_length=2, max_length=40)


class CustomerOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    name: str
    phone: str
    town: str


class JobIn(BaseModel):
    customer_id: int
    device: Device
    problem: str = Field(min_length=3, max_length=200)
    urgent: bool = False


class JobChange(BaseModel):
    """Only the fields that were sent are used, so the defaults never count."""

    status: Status = "waiting"
    price: int | None = Field(default=None, gt=0)


class JobOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    customer_id: int
    device: str
    problem: str
    status: str
    urgent: bool
    price: int | None
    received_on: date
