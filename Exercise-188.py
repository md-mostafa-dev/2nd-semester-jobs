with open("students.txt", "r") as f1, open("simple_lines.txt", "r") as f2:
 data1 = f1.read()
 data2 = f2.read()


# Merging
with open("simple-merged.txt", "w") as m:
 m.write(data1 + data2)
print("Files merged successfully into 'simple-merged.txt'.")