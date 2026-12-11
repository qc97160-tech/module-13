def class_averages(grades):
    averages = [0, 0, 0]
    for name in grades:
        for i in range(3):
            averages[i] = averages[i] + grades[name][i]
    for i in range(3):
        averages[i] = averages[i] / len(grades)
    return averages

grades = {
    "Adams": [88, 90, 85],
    "Baker": [92, 95, 89],
    "Clark": [75, 70, 80],
    "Davis": [64, 72, 68],
    "Evans": [99, 94, 97]
}

averages = class_averages(grades)

print(f"{'Student':<10}{'Grade 1':>9}{'Grade 2':>9}{'Grade 3':>9}{'Average':>10}")
print("-" * 47)

for name in grades:
    student_average = (grades[name][0] + grades[name][1] + grades[name][2]) / 3
    print(f"{name:<10}{grades[name][0]:>9}{grades[name][1]:>9}{grades[name][2]:>9}{student_average:>10.2f}")

print("-" * 47)
print(f"{'Class avg':<10}{averages[0]:>9.2f}{averages[1]:>9.2f}{averages[2]:>9.2f}")
