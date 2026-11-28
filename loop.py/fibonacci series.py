a=0
b=1
for i in range(10):
    sum=a+b
    print(sum)
    a=b
    b=sum
    
    

##through while loop
i=0
a=0
b=1
while i<10:
    sum=a+b
    print(sum,end=",")
    a=b
    b=sum
    i+=1