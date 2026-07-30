ac = input("Enter an Alphabet Character:")

low_cha = ac.lower()

if low_cha in ['a','e','i','o','u']:
    print(ac,"is a vowel")
elif low_cha.isalpha():
    print(ac,"is a consonant")
else:
    print("Invalid Input please enter an alphabet....")