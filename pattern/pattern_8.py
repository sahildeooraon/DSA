def pattern_8(n):
    for i in range(n,0,-1):
        for j in range(n-i):
            print(" ",end="")
        for k in range(i*2-1):
            print("*",end="")
        print()
t=int(input("Enter the no. of times:"))
for l in range(t):
    n=int(input("Enter a no:"))
    pattern_8(n)