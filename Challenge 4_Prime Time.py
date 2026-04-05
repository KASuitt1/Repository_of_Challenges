num = int(input("Enter a number: "))
 
for i in range(2, num):
    if (num % i == 0):
        print("This is NOT a Prime number")
        break
else:
        print("This IS a Prime number")


