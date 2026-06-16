n=int(input("Enter a number to check if power of 2: "))
if n&(n-1) == 0:
    print("The number is power of 2")
else:
    print("The number is not a power of 2")