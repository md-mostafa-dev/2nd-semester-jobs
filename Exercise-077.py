num = int(input("Enter a number: "))
if num <= 1 :
    print(num,"Is Not a Prime Number")
else:
    is_prime = True
    for i in range(2,int(num**0.5)):
        if num % i == 0 :
            is_prime = False
            break
    if is_prime:
        print(num, "Is Prime Number ")
    else:
        print(num, "Is Not a Prime Number")
