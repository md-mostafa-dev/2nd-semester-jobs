i_num = int(input("Enter a Number : "))

t = 0

for num in range(5,i_num+1,5):
    t += num
print("Sum of number divisible by 5 to",i_num,"is",t)