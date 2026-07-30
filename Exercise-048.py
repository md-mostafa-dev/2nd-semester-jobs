n1 = float(input("Enter the first number\t: "))
n2 = float(input("Enter the second number\t: "))
n3 = float(input("Enter the third number\t: "))

if n1 >= n2 and n1 >= n3:
    print("largest number is ",n1)
elif n2 >= n1 and n2 >= n3:
    print("largest number is ", n2)
else:
    print("largest number is ",n3)