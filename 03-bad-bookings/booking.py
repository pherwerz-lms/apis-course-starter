from datetime import date
from typing import Literal

from pydantic import BaseModel, Field, field_validator


class Booking(BaseModel):
    # TODO name:   text with 2 to 80 characters
    # TODO phone:  text that is exactly 11 digits and begins with 0
    # TODO device: only "phone", "tablet" or "laptop"
    # TODO day:    a date, and never a Sunday (write a field_validator)
    # TODO price:  a whole number above 0, or None. It may be left out.
    pass
