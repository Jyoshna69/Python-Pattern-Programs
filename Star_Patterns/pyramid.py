n = int(input("Enter value of n:"))
for i in range(n):
    for k in range(1,n-i+1):
        print(" ", end="")
    for j in range(2*i+1):
        print("*", end="")
    print(" ")