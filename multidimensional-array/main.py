students = [
    ("A", 80, 100),
    ("B", 70, 80),
    ("C", 100, 90),
    ("D", 85, 95),
    ("E", 90, 100),
    ("F", 50, 80),
    ("G", 65, 75),
    ("H", 77, 88),
    ("I", 87, 98)
]

total_final_score = 0

print("Final Score")

for student in students:
    name, uts, uas = student
    final_score = (uts * 0.4) + (uas * 0.6)
    print(f"Students {name} : {final_score:.2f}")
    total_final_score += final_score

average_score = total_final_score / len(students)

print(f"Average Final Score of Class : {average_score:.2f}")
