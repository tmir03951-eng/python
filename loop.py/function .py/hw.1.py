
##checking palandroom

def check_palandrom():
    word=input("the word is:")
    reverse=word[::-1]
    print(reverse)
    print("is the word is palandroom",word==reverse)


def factorial():
    fact=1
    n=int(input("enter the number:"))
    for i in range(1,n+1):
     fact*=i
    print("the fact of number is",fact)
    

def make_dimond_of_emoji():
    
 for i in range(1,6):
    for j in range(1,6-i):
        print("  ",end="")
    for k in range(i*2-1):
        print("🤑",end="")
    print()   
    
 for i in range(5,0,-1):
    for j in range(1,6-i):
        print("  ",end="")
    for k in range(2*i-1):
        print("🤑",end="")
    print()
    
    
    
    
    
def check_armstrong_number():
    num=input("enter a number:> ")
    sum=0
    i=0
    t1=tuple(num)
    r=int(t1[0])**len(num)+int(t1[1])**len(num)+int(t1[2])**len(num)
    if str(r)==num:
     print('the given num is armstrong..')
    else:
     print('not an armstrong number')
     
     
make_dimond_of_emoji()                                   ##in 4 mai sa jo print kr na hoga ussa neecha likho
    


