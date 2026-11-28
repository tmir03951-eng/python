def factorial():
    fact=1
    n=int(input("enter the number:"))
    for i in range(1,n+1):
     fact*=i
    print("the fact of number is",fact)
    
factorial()