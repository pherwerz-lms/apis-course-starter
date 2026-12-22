"""Feeds six bookings to your model and prints how many errors each one has."""

from pydantic import ValidationError

from booking import Booking

BOOKINGS = {
    "A": {"name": "Amina Yusuf", "phone": "08005550101", "device": "phone", "day": "2027-02-01"},
    "B": {"name": "A", "phone": "08005550101", "device": "phone", "day": "2027-02-01"},
    "C": {"name": "Chidi Nwosu", "phone": "0800-555", "device": "fridge", "day": "2027-02-01"},
    "D": {"name": "Funke Alabi", "device": "tablet", "day": "next week"},
    "E": {},
    "F": {"name": "Grace Eze", "phone": "08005550105", "device": "laptop", "day": "2027-02-07", "price": 0},
}

for letter, data in BOOKINGS.items():
    try:
        booking = Booking.model_validate(data)
    except ValidationError as error:
        places = ", ".join(str(one["loc"][0]) for one in error.errors())
        print(f"{letter}: {error.error_count()} ({places})")
    else:
        print(f"{letter}: 0, booked for {booking.day:%A}")
