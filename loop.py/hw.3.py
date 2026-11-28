
for i in range(1,6):
    for j in range(1,6-i):
        print(" ",end="")
    for k in range(i*2-1):
        print("*",end="")
    print()   
    
for i in range(5,0,-1):
    for j in range(1,6-i):
        print(" ",end="")
    for k in range(2*i-1):
        print("*",end="")
    print()




##second example
i=1
while i<11:
    j=1
    while j<11-i:
        print(" ",end="")
        j+=1
    k=1
    while k <i*2:
        print("*",end="")
        k+=1
    print()
    i+=1




