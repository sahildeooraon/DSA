def pattern_9(n):
    for j in range(n):
        for k in range(n-j-1):
            print(" ",end="")
        for l in range(j*2+1):
            print("*",end="")
        print()
    for m in range(n,0,-1):
        for o in range(n-m):
            print(" ",end="")
        for p in range(m*2-1):
            print("*",end="")
        print()
t=int(input("Enter the no. of times:"))
for q in range(t):
    n=int(input("Enter a no:"))
    pattern_9(n)