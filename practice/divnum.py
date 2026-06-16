while(True):
    n=int(input("Enter a number with the last digit as 3: "))
    if n%10!=3:
        print("The lst digit of given number is not 3 so try again.")
    else:
        break
c=11
while(c%n!=0):
    c=int(str(c)+'1')
print("The smallest all 1 number divisible by",n,': ',c)