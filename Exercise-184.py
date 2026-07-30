with open("simple_lines.txt", "w") as f:
    f.write("Line 1: Hello\nLine 2: there\nLine 3: i\'m\nLine 4: Here")
with open("simple_lines.txt", "r") as file:
    lines = file.readlines()
    print("Total lines in file:", len(lines))

    