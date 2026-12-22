"""The customers and repairs of the shop from the SQL course. All of it is invented."""

# name, phone, town
CUSTOMERS = [
    ("Amina Yusuf", "08005550101", "Ikeja"),
    ("Chidi Nwosu", "08005550102", "Yaba"),
    ("Funke Alabi", "08005550103", "Surulere"),
    ("Ibrahim Lawal", "08005550104", "Ikeja"),
    ("Grace Eze", "08005550105", "Lekki"),
    ("Segun Ojo", "08005550106", "Yaba"),
    ("Halima Abubakar", "08005550107", "Ikeja"),
    ("Emeka Obi", "08005550108", "Surulere"),
    ("Blessing Udo", "08005550109", "Lekki"),
    ("Yemi Cole", "08005550110", "Ikeja"),
    ("Zainab Bako", "08005550111", "Yaba"),
    ("Daniel Essien", "08005550112", "Surulere"),
]

# customer, device, problem, status, urgent, price, received on
JOBS = [
    (1, "phone", "Cracked screen", "finished", False, 25000, "2026-01-06"),
    (2, "phone", "Battery drains fast", "finished", False, 14000, "2026-01-09"),
    (3, "laptop", "Keyboard not working", "finished", True, 35000, "2026-01-14"),
    (1, "tablet", "Cracked screen", "finished", False, 45000, "2026-01-20"),
    (5, "phone", "Will not charge", "finished", True, 9000, "2026-01-27"),
    (7, "phone", "Cracked screen", "finished", False, 25000, "2026-02-02"),
    (4, "phone", "No sound", "finished", False, 8000, "2026-02-04"),
    (2, "laptop", "Battery drains fast", "finished", False, 38000, "2026-02-10"),
    (9, "phone", "Cracked screen", "finished", True, 27000, "2026-02-13"),
    (1, "phone", "Battery drains fast", "finished", False, 14000, "2026-02-18"),
    (8, "phone", "Will not charge", "finished", False, 9000, "2026-02-25"),
    (3, "phone", "Cracked screen", "finished", False, 25000, "2026-03-02"),
    (5, "laptop", "Will not start", "finished", True, 40000, "2026-03-05"),
    (7, "tablet", "Cracked screen", "finished", False, 45000, "2026-03-11"),
    (2, "phone", "No sound", "finished", False, 8000, "2026-03-17"),
    (12, "phone", "Broken back cover", "finished", False, 12000, "2026-03-19"),
    (4, "phone", "Battery drains fast", "finished", True, 15000, "2026-03-23"),
    (9, "laptop", "Keyboard not working", "finished", False, 35000, "2026-03-30"),
    (8, "phone", "Cracked screen", "finished", False, 25000, "2026-04-01"),
    (1, "phone", "Camera is blurred", "in progress", False, 22000, "2026-04-08"),
    (7, "phone", "Will not charge", "finished", False, 9000, "2026-04-13"),
    (3, "laptop", "Battery drains fast", "in progress", True, 38000, "2026-04-20"),
    (12, "tablet", "Will not start", "waiting", False, None, "2026-04-27"),
    (6, "phone", "Cracked screen", "waiting", True, None, "2026-04-28"),
]
