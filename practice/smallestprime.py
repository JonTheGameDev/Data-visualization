def isprime(x):
    for i in range(2,x//2+1):
        if x%i==0:
            return False
    return True
n=int(input("Enter the starting value: "))
n+=1
while(not isprime(n)):
    n+=1
print("The next prime after the starting value: ",n)