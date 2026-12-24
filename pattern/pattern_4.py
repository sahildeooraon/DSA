def pattern_4(n):
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(i,end="")
        print()
t=int(input("Enter the no. of time:"))
for k in range(t):
    n=int(input("Enter a no:"))
    pattern_4(n)