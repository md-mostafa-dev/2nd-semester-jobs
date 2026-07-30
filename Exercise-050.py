year = int(input("Enter a Year\t: "))

if (year % 400 == 0) or (year % 4 == 0 and year % 100 != 0):
    print(year,"Is a Leap Year.")

else:
    print(year,"Isn\'t a Leap Year.")