list1=[]
list2=[i for i in range(0,11)]       ##if we need square then we have to square fist i
print(list2)




##example
list1=[1,22,54,67,87]
list2=[i**2 for i in list1]
print(list2)


##print name in uppercase
name=["sachin","dhoni","virat"]
name_upper=[i.upper() for i in name]
print(name_upper)



##check even number
list1=[1,22,54,67,87]
even=[i for i in list1 if i%2==0]
print(even)



##name in upper starts with a
        
        
names=["adil","basit","imroz","ikhlaq","adnan","asif"]
l3=[i.upper() for i in names if i.startswith("a")  ]
print(l3)




##extract greater then 10
num=[5,12,8,25,3,45,10,60]
l5=[i for i in num if i>10]
print(l5)


##using tuple
t1=(12,13,43,54)
t2=(i for i in range(1,10))
print(t2)                           ##it is not possible to add t1 and t2


##using tuple and convert to list
t1=12,32,44,55          ##but t1 remains in tuple
t2=(i for i in t1)
print(list(t2))                           




##reserection is in the grand finals and i am sooo happy 😍(and i also feel that resurection take trophy to home)(and dafiqq the distroyer become the mvp....)
