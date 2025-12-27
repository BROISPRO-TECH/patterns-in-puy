# pattern like first line 5 then 2nd line 4 then 3rd line 3 then 4th line 2 then 5th line 1
for i in range(7,0,-1):
    for j in range(1,i-1):
        print("*", end="")
    print()