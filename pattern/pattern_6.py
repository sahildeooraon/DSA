def pattern_6(n):
    for i in range(n,0,-1):
        for j in range(1,i+1):
            print(j,end="")
        print()
t=int(input("Enter the no. of times:"))
for k in range(t):
    n=int(input("Enter a no:"))
    pattern_6(n)