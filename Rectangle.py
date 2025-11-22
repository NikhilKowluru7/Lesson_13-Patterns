row = int(input("Enter the number of rows: "))
col = int(input("Enter the number of columns: "))
print("\n\nPattern of rectangle\n\n")
for i in range(row):
    for j in range (col):
        print("⚽",end = " ")
    print()