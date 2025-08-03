print("Mirrored right angled triangle pattern of stars(*):")
n=int(input("Enter the number of rows for mirrored right angled triangle: "))

for i in range(n):
    for j in range(i+1):
        print("* ",end="")
    print()

for i in range(n):
    for j in range(i-1, n-1):
        print("* ",end="")
    print()

