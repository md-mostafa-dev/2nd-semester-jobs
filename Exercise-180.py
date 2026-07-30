with open("myfile.txt", "w") as file:
    file.write("This is completely new text.\n")
    file.write("Previous contents have been overwritten.\n")
    file.write("Mostafa's program has successfully overwritten the file.")
print("New data overwritten successfully.")
