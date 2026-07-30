marks = int(input("Enter a Marks (0-100)\t: "))

if marks<0 or marks>100:
    print("Invalid Marks !")

elif marks>=80:
    print("Grade | A+")
elif marks>=70:
    print("Grade | A")
elif marks >=60:
    print("Grade | A-")
elif marks>=50:
    print("Grade | B")
elif marks>=40:
    print("Grade | C")
elif marks>=33:
    print("Grade | D")

else:
    print("Grade | F (FAIL)")