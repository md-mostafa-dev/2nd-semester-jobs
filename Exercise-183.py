with open("myfile.txt", "w") as f:
    f.write("Python is a powerful and easy programming language.")
with open("myfile.txt", "r") as file:
    content = file.read()
    words = content.split()
    print("Total words in file:", len(words))
