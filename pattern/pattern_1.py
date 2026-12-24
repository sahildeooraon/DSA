# take input n and print n row and n column of stars
def star(n):
    for i in range(n) :
        for j in range(n):
            print("* ",end="")
        print()
t=int(input("No. of times:"))

for k in range (t):
    n=int(input("Enter a number: "))
    star(n)
    print("\n")