with open("results.txt", "w") as file:
    file.write("101 - Mostafa - A+\n")
    file.write("102 - Rohan - A\n")
    file.write("103 - Nibraj - A+\n")

print("--- Result Sheet ---")
print("Roll | Name | Grade")
print("----------------------------")
with open("results.txt", "r") as file:
    for line in file:
        roll, name, grade = line.strip().split("-")
        print(f"{roll:<4} | {name:<13} | {grade}")
