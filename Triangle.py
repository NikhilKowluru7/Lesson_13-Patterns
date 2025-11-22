row = int(input("Enter the number of rows: "))
print("\n\nPattern of triangles\n\n")
for i in range(1,row+1):
    for j in range (i):
        print("⚽",end=" ")
    print()