students = [
    {"roll": 1, "name": "Mostafa", "gpa": 4.00},
    {"roll": 2, "name": "Sayem", "gpa": 3.53},
    {"roll": 3, "name": "Rohan", "gpa": 3.60},
    {"roll": 4, "name": "Nibraj", "gpa": 3.66},
    {"roll": 5, "name": "Habib", "gpa": 3.23}
]
with open("students.txt", "w") as file:
    file.write("Roll | Name | GPA\n")
    file.write("---------------------\n")
    for s in students:
        file.write(f"{s['roll']} | {s['name']:<6} | {s['gpa']}\n")
print("Student records saved to 'students.txt'.")