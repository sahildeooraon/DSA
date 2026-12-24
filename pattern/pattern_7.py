#make a star pramide
def pattern_7(n):
    for i in range(n):
        for j in range(n - i - 1):
            print(" ", end="")
        for l in range(2 * i + 1):
            print("*", end="")
        print()
t=int(input("Enter the no. of times:"))
for k in range(t):
    n=int(input("Enter a no:"))
    pattern_7(n)