def pattern_10(n):
    for i in range(1,n+1):
        for j in range(i):
            print("*",end="")
        print()
    for k in range(n-1, 0, -1):
        for l in range(k):
            print("*",end="")
        print()
t=int(input("Enter the no. of times:"))
for q in range(t):
    n=int(input("Enter a no:"))
    pattern_10(n)