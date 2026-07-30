input_num = int(input("Enter a number to count : "))

print("Count form",input_num,"to 1 : ")
for num in range(input_num,0,-1):
    print(num,end="")