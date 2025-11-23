rows = int(input("Enter the number of rows: "))
space = rows
print("\n\nPattern of mirrored triangle\n\n")
for i in range (1,rows+1):
    for j in range (space-i):
        print(end=" ")
    
    for j in range (i):
        print("⚽",end=" ")
    print()