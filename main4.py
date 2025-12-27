print("The pattern of numbers is here(1,2......): ")
rows = int(input("Enter the number of rows you want in our pattern: "))
no=1
for i in range(1,rows+1):
    for j in range(1,i+1):
        print(no,end=" ")
        no+=1
    print()