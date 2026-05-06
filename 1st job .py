#1st Job 
#basic print 
print("Bangladesh Techical Education Board")

#Function print
def Show():
    print("Bangladesh Technical Education Board")
Show()

#Summtion
def Summtion():
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))
    print("Sum is:",a+b)
Summtion()

#Subtraction

def Subtraction():
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))
    print("Sub is:",a-b)
Subtraction()

#Multiplication
def Multiplication():
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))
    print("Mul is:",a*b)
Multiplication()

#Divition
def Divition():
    a = float(input("Enter the first number: "))
    b = float(input("Enter the second number: "))
    print("Div is:",a/b)
Divition()

#CircleaArea
import math
r = float(input("the radius : "))
print("Area of circle:" ,math.pi*r*r)

#Triangle Area
def Trianglearea():
    a = float(input("Enter the Base: "))
    b = float(input("Enter the Height: "))
    print("Area of Tringle:", 0.5*a*b)
Trianglearea()

#Rectangle Area
def Rectanglearea():
    a = float(input("Enter the Length: "))
    b = float(input("Enter the Width: "))
    print("Area of Rectangle:",a*b)
Rectanglearea()
#celsicus To Fahrenheit
def C_To_F():
    c = float(input("Enter The Ceksicus Temperature : "))
    print("Fahrenheit Temperature is: ",(c*1.5)-32)
C_To_F()

#Fahrenheit To Celsicus
def F_To_C():
    F = float(input("Enter the Fahrenheit Temperature: "))
    print("Celsicus Temperature is:", (F-32)*5/9)
F_To_C()

#Frist job End
