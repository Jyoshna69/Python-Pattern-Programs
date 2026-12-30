n = int(input("Enter value of n:"))
for i in range(n):
    for j in range(1,n-i+1):
        print("*", end=" ")
    print(" ")