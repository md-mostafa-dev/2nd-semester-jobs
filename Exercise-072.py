n = int(input("Enter a number :"))

tp = abs(n)
r_num = 0

while tp > 0:
    digit = tp % 10
    r_num = (r_num * 10) + digit
    tp = tp // 10 

if n < 0:
    r_num = -r_num
print("Reverse number is:",r_num)