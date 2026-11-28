    
##mini calculator
print("       ---<>:<>:<>:<>:<>---WELCOME TO MY MINI CALCULATOR---<>:<>:<>:<>:<>---")



num1=int(input("enter first number ::>  "))
num2=int(input("enter second number ::>  "))
operation=input("enter operation ::>  ")

if operation=="+":
    print("the sum of num1 and num2 is :>",num1+num2)
elif operation=="-":
    print("the subtraction of num1 and num2 is :>",num1-num2) 
elif operation=="*":
    print("the multiplication of num1 and num2 is :>",num1*num2)
elif operation=="/":
    print("the division of num1 and num2 is :>",num1/num2)
elif operation=="//":
    print("the floor division of num1 and num2 is :>",num1//num2)
elif operation=="%":
    print("the modulus of num1 and num2 is :>",num1%num2)

else:
    print("the operation is not valid in this mini calculator😶")




