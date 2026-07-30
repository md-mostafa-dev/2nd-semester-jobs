N= int(input("Enter N:"))
t = 0
for i in range(2,N+1,2):
    t+= i**2
print("Sum of even square series is:",t)
