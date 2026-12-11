grades = {
    "Adams": 88,
    "Baker": 92,
    "Clark": 75,
    "Davis": 64,
    "Evans": 99
}

total = 0

print(f"{'Student':<16}{'Grade':>8}")
print("-" * 24)

for name in grades:
    print(f"{name:<16}{grades[name]:>8}")
    total = total + grades[name]

average = total / len(grades)

print("-" * 24)
print(f"{'Class average':<16}{average:>8.2f}")
