rows = int(input("Enter the number of rows: "))
space = rows-1
print("\n\nPattern of a pyramid\n\n")
for i in range(1,rows+1):
    for j in range (1,space+1):
        print(end=" ")
    space = space-1
    
    for j in range (2*i-1):
        print(end ="*")
    print()

