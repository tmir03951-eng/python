##normally
def square(num):
    return num**2
print(square(7))



##lamda:it is anynomous function that simplynany task very fast...........
a=lambda num: num**2
print(a(8))



##sum
a=lambda b,c,d:b+c+d
print(a(10,22,44))


##if else use (using lambda)
check=lambda num:"even"if num%2==0 else "odd"
print(check(23))



##positive negative check
check1=lambda num:"positive" if num>0 else "negative"
print(check1(-4))



##map()...........
num=[1,2,3,4,5]
result=map(lambda num:num**2,num)
print(list(result))


##using def
def square(num):
    return num**2

number=num=[1,2,3,4,5,6]
result=map(square,number)
print(list(result))                 ##we can also use tuple in the place of list



##upper using map







##filter.........
l1=[22,33,44,34,25,67]
even=filter(lambda x:x%2==0,l1)
print(list(even))




##odd
l1=[22,33,44,34,25,67]
odd=filter(lambda x:x%2!=0,l1)
print(list(odd))