with open("myfile.txt", "r") as file:
    text = file.read().lower()
vowels = "aeiou"
vowel_count = sum(1 for char in text if char in vowels)
print("Total vowels in file:", vowel_count)
