m = int(input("Enter a Marks\t: "))

pass_marks = 33

if m < 0 or m > 100:
	print("Invalid Marks !")

elif m>=pass_marks:
	print("Congratulations! You Passed")
else:
	print("Sorry! You Failed")