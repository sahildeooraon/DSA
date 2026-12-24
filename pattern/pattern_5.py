def pattern_5(n):
    for i in range(n, 0, -1):
        for j in range(i):
            print("*",end="")
        print()
t=int(input("Enter the no. of times:"))
for k in range(t):
    n=int(input("Enter a no:"))
    pattern_5(n)