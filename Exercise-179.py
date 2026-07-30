try:
    with open("myfile.txt", "r") as file:
        content = file.read()
    print("--- File Content ---")
    print(content)
except FileNotFoundError:
    print("Error: The specified file does not exist!")
