def pattern_2(n):
    for i in range(n):
        for j in range(i+1):
            print("*",end="")
        print()
t=int(input("Enter the no. of times:"))
for k in range(t):
    n=int(input("Enter a no:"))
    pattern_2(n)