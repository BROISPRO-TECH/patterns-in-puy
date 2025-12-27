print("The pyramid of stars is here(*): ")
n = int(input("Enter the number of rows you want in your pyramid: "))
for i in range(n):
    for j in range(i+1):
        print("* ", end="")
    print()