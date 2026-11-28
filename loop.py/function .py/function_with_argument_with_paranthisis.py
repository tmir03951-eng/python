# def sum(x,y):
#     a=x
#     b=y
#     print(a+b)
# sum(10,20)



def minicalculator(a,b,oper):
    x=a
    y=b
    if oper=="+":
        print(x+y)
    elif oper=="-":
        print(x-y)
    elif oper=="*":
        print(x*y)
    else:
        print("no result invalid symbol")
num1=int(input("enter fist number:>"))
num2=int(input("enter second number:>"))
operator=input("enter operation (*/+/-): ")
minicalculator(num1,num2,operator)
    