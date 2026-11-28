# ##using for loop


# status=True
# for i in range(2,(7/2)):
#     if i%2==0:
#         status=False
#         break
    
# if status==True:
#     print("the number is prime")
# else:
#     print("not prime number")
    
    
    
##using while loop

status= True
num=int(input("enter the number:> "))
i=2
while i<int(num/2):
    if num%i==0:
        status=False
        break
    i+=1
if status==True:
    print("the number is prime")
else:
    print("the number is not prime")