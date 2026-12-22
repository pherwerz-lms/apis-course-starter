"""What clients send, and what they get back."""

from datetime import date
from typing import Literal

from pydantic import BaseModel, ConfigDict, EmailStr, Field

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
    note: str | None = Field(default=None, max_length=500)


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
    note: str | None


class JobPage(BaseModel):
    """One page of a list, and where the next one begins."""

    items: list[JobOut]
    total: int
    next_offset: int | None


class Registration(BaseModel):
    email: EmailStr
    password: str = Field(min_length=10, max_length=200)
    name: str = Field(min_length=2, max_length=80)
    phone: str = Field(pattern=r"^0\d{10}$")
    town: str = Field(min_length=2, max_length=40)


class UserOut(BaseModel):
    """An account as others may see it. The hash of the password is not in it."""

    model_config = ConfigDict(from_attributes=True)

    id: int
    email: str
    role: str
    customer_id: int | None


class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ReportIn(BaseModel):
    customer_id: int


class TaskOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)

    id: int
    kind: str
    status: str
    attempts: int
