# Calculate the failure rate of each part type using two dicts

parts = [
    {"type": "screen",  "model": "A15",     "shop": "Hadi", "faulty": True},
    {"type": "battery", "model": "Note 12", "shop": "Ali",  "faulty": False},
    {"type": "screen",  "model": "A54",     "shop": "Sami", "faulty": True},
    {"type": "flex",    "model": "A15",     "shop": "Ali",  "faulty": False},
    {"type": "battery", "model": "A54",     "shop": "Hadi", "faulty": True},
    {"type": "screen",  "model": "Note 12", "shop": "Ali",  "faulty": False},
]

total_counts = {}
for part in parts:
    part_type = part["type"]
    if part_type in total_counts:
        total_counts[part_type] = total_counts[part_type] + 1
    else:
        total_counts[part_type] = 1

print(total_counts)

faulty_counts = {}
for part in parts:
    if part["faulty"]:
        part_type = part["type"]
        if part_type in faulty_counts:
            faulty_counts[part_type] = faulty_counts[part_type] + 1
        else:
            faulty_counts[part_type] = 1

print(faulty_counts)

for part_type in total_counts:
    if part_type in faulty_counts:
        faulty = faulty_counts[part_type]
    else:
        faulty = 0
    rate = faulty / total_counts[part_type]
    print(part_type, rate)
