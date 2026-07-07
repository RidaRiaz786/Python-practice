students = {
    "Ali": 85,
    "Sara": 92,
    "Usman": 78
}

total = 0
for name, grade in students.items():
    print(f"{name} scored {grade}")
    total= total + grade
print(total)

average = total / len(students)
print(f"Class average: {average}")