def pattern_3(n):
    for i in range(1,n+1):
        for j in range(1,i+1):
            print(j,end="")
        print()
t=int(input("Enter the no. of times:"))
for k in range(t):
    n=int(input("Enter a number:"))
    pattern_3(n)