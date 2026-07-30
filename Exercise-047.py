N1 = int(input("Enter the first Number:"))
N2 = int(input("Enter the second Number:"))

if N1 < N2:
    print(N1, "is the smallest number.")
elif N2 < N1:
    print(N2, "is the smallest number.")
else:
    print("Both numbers are equal.")