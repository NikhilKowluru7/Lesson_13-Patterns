rows = int(input("Enter the number of rows: "))
number = 1
print("\n\nPattern of Floyd's triangle\n\n")
for i in range(1,rows+1):
    for j in range(i):
        print(number,end =" ")
        number+=1
    print()
