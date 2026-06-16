def compress(x):
    l=len(x)
    i=0
    final=""
    while(i<l):
        temp=x[i]
        c=1
        while i<l and x[i]==x[i+1]:
            i+=1
            c+=1
        
