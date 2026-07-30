num = int(input("Enter a positive number : "))

if num < 0:
    print("Factorial does not exist for negative numbers")
elif num == 0:
    print("The factorial of 0 is 1")
else:
    f = 1
    for c in range(1,num+1):
        f *= c
    print("The factorial of", num, "is", f)