with open("myfile.txt", "r") as src:
    data = src.read()
with open("myfile-copy.txt", "w") as dest:
    dest.write(data)
    
print("File copied successfully to 'myfile-copy.txt'.")
