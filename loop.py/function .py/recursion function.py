


# def countdown (n):
#     if n==0:
#         return 
#     print(n)
#     countdown(n-1)
# countdown(5)


# ##square

# def countdown (n):
#     if n==0:
#         return 
#     print(n**2)
#     countdown(n-1)
# countdown(5)


##accending order
def count(n):
    if n==11:
        return 
    print(n)
    count(n+1)
count(0)




def countdown (n):
    if n==100:
        return 
    print(n)
    countdown(n+2)
countdown(0)


##multiple of any number
def table(n,i):
    if i ==11:
        return
    print(n,"x",i,"=",n*i)
    table(n,i+1)
table(2,1)